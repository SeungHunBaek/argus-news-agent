"""
CrewAI 뉴스 요약 봇 - 웹 UI

Flask 기반 웹 인터페이스로 뉴스 요약 서비스 제공
"""

import os
import json
import time
from datetime import datetime
from pathlib import Path
from flask import Flask, render_template, request, Response, jsonify, stream_with_context
from dotenv import load_dotenv
from src.crew import NewsAutomationCrew
import glob
import markdown

# 환경변수 로드
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

# 전역 상태 관리
current_task = None


def validate_api_keys():
    """API 키 검증"""
    errors = []

    if not os.getenv("OPENAI_API_KEY"):
        errors.append("OPENAI_API_KEY가 설정되지 않았습니다.")

    if not os.getenv("SERPER_API_KEY"):
        errors.append("SERPER_API_KEY가 설정되지 않았습니다.")

    return errors


@app.route('/')
def index():
    """메인 페이지"""
    api_errors = validate_api_keys()
    return render_template('index.html', api_errors=api_errors)


@app.route('/history')
def history():
    """히스토리 페이지 - 과거 리포트 목록"""
    reports = []

    # summary_report_*.md 파일 찾기
    for filepath in sorted(glob.glob("summary_report_*.md"), reverse=True):
        filename = os.path.basename(filepath)
        # 파일명에서 타임스탬프 추출
        timestamp_str = filename.replace("summary_report_", "").replace(".md", "")

        try:
            # YYYYMMDD_HHMMSS 형식 파싱
            dt = datetime.strptime(timestamp_str, "%Y%m%d_%H%M%S")
            formatted_date = dt.strftime("%Y년 %m월 %d일 %H:%M:%S")

            # 파일 첫 줄에서 제목 추출
            with open(filepath, 'r', encoding='utf-8') as f:
                first_line = f.readline().strip()
                title = first_line.replace("# ", "").replace("📅", "").strip()

            reports.append({
                'filename': filename,
                'timestamp': timestamp_str,
                'date': formatted_date,
                'title': title
            })
        except Exception as e:
            continue

    return render_template('history.html', reports=reports)


@app.route('/view/<filename>')
def view_report(filename):
    """리포트 보기"""
    try:
        filepath = Path(filename)

        # 보안: 경로 검증
        if not filepath.name.startswith("summary_report_") or not filepath.name.endswith(".md"):
            return "잘못된 파일명입니다.", 400

        if not filepath.exists():
            return "파일을 찾을 수 없습니다.", 404

        # 마크다운 읽기 및 HTML 변환
        with open(filepath, 'r', encoding='utf-8') as f:
            md_content = f.read()

        html_content = markdown.markdown(
            md_content,
            extensions=['extra', 'codehilite', 'nl2br']
        )

        # 타임스탬프 추출
        timestamp_str = filename.replace("summary_report_", "").replace(".md", "")
        dt = datetime.strptime(timestamp_str, "%Y%m%d_%H%M%S")
        formatted_date = dt.strftime("%Y년 %m월 %d일 %H:%M:%S")

        return render_template(
            'view.html',
            html_content=html_content,
            filename=filename,
            date=formatted_date
        )

    except Exception as e:
        return f"오류: {str(e)}", 500


@app.route('/generate', methods=['POST'])
def generate():
    """뉴스 요약 생성 - SSE 스트리밍"""
    data = request.get_json()
    topic = data.get('topic', '').strip()

    if not topic:
        return jsonify({'error': '주제를 입력해주세요.'}), 400

    # API 키 검증
    api_errors = validate_api_keys()
    if api_errors:
        return jsonify({'error': '\n'.join(api_errors)}), 400

    def generate_stream():
        """SSE 스트림 생성"""
        try:
            # 시작 메시지
            yield f"data: {json.dumps({'type': 'start', 'message': f'\"{topic}\" 관련 뉴스를 검색하고 있습니다...'}, ensure_ascii=False)}\n\n"
            time.sleep(0.5)

            # Progress 메시지
            yield f"data: {json.dumps({'type': 'progress', 'message': 'Researcher 에이전트가 뉴스를 수집하고 있습니다...'}, ensure_ascii=False)}\n\n"

            # Crew 실행
            crew = NewsAutomationCrew(topic)
            crew_output = crew.kickoff()
            result = crew_output.raw

            # Writer 진행 메시지
            yield f"data: {json.dumps({'type': 'progress', 'message': 'Writer 에이전트가 한국어 요약을 작성하고 있습니다...'}, ensure_ascii=False)}\n\n"
            time.sleep(0.5)

            # Empty State 검증
            if not result or "뉴스를 찾을 수 없" in result or len(result) < 100:
                yield f"data: {json.dumps({'type': 'error', 'message': f'\"{topic}\"에 대한 뉴스를 찾을 수 없습니다. 다른 주제를 시도해보세요.'}, ensure_ascii=False)}\n\n"
                return

            # 파일 저장
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"summary_report_{timestamp}.md"

            with open(filename, "w", encoding="utf-8") as f:
                f.write(result)

            # 성공 메시지
            yield f"data: {json.dumps({'type': 'success', 'filename': filename, 'content': result}, ensure_ascii=False)}\n\n"

        except Exception as e:
            error_msg = str(e)
            if "authentication" in error_msg.lower() or "api key" in error_msg.lower():
                yield f"data: {json.dumps({'type': 'error', 'message': 'OpenAI API 인증에 실패했습니다. API 키를 확인해주세요.'}, ensure_ascii=False)}\n\n"
            else:
                yield f"data: {json.dumps({'type': 'error', 'message': f'오류 발생: {error_msg}'}, ensure_ascii=False)}\n\n"

    return Response(
        stream_with_context(generate_stream()),
        mimetype='text/event-stream',
        headers={
            'Cache-Control': 'no-cache',
            'X-Accel-Buffering': 'no'
        }
    )


@app.route('/api/check-keys')
def check_api_keys():
    """API 키 상태 확인"""
    errors = validate_api_keys()
    return jsonify({
        'valid': len(errors) == 0,
        'errors': errors
    })


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 CrewAI 뉴스 요약 봇 웹 서버 시작")
    print("=" * 60)
    print()

    # API 키 검증
    api_errors = validate_api_keys()
    if api_errors:
        print("⚠️  경고: API 키가 설정되지 않았습니다:")
        for error in api_errors:
            print(f"   - {error}")
        print()
        print("💡 .env 파일을 확인하고 API 키를 설정하세요.")
        print()
    else:
        print("✅ API 키가 정상적으로 설정되었습니다.")
        print()

    print("📡 서버 주소: http://localhost:5001")
    print("   - 메인 페이지: http://localhost:5001/")
    print("   - 히스토리: http://localhost:5001/history")
    print()
    print("종료하려면 Ctrl+C를 누르세요.")
    print("=" * 60)
    print()

    app.run(debug=True, host='0.0.0.0', port=5001)
