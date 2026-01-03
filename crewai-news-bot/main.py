"""
CrewAI 뉴스 요약 봇 - 메인 실행 파일

사용자로부터 주제를 입력받아 뉴스를 검색하고 한국어로 요약합니다.
"""

import os
from datetime import datetime
from dotenv import load_dotenv
from src.crew import NewsAutomationCrew


def validate_api_keys():
    """
    필수 API 키 검증

    OPENAI_API_KEY와 SERPER_API_KEY가 모두 설정되어 있는지 확인합니다.
    """
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ 오류: OPENAI_API_KEY가 설정되지 않았습니다.")
        print("해결 방법: .env 파일에 OPENAI_API_KEY=your-key-here 를 추가하세요.")
        print("\nAPI 키 발급: https://platform.openai.com/api-keys")
        exit(1)

    if not os.getenv("SERPER_API_KEY"):
        print("❌ 오류: SERPER_API_KEY가 설정되지 않았습니다.")
        print("해결 방법: .env 파일에 SERPER_API_KEY=your-key-here 를 추가하세요.")
        print("\nAPI 키 발급: https://serper.dev/api-key")
        exit(1)


def get_user_input():
    """
    사용자로부터 뉴스 주제 입력받기

    Returns:
        str: 사용자가 입력한 주제
    """
    topic = input("요약할 뉴스 주제를 입력하세요 (예: 삼성전자 주가, AI 트렌드): ").strip()

    if not topic:
        print("❌ 오류: 주제를 입력해주세요.")
        exit(1)

    return topic


def run_crew(topic):
    """
    Crew 실행 및 결과 반환

    Args:
        topic (str): 검색할 뉴스 주제

    Returns:
        str: 한국어 마크다운 요약 결과
    """
    print(f"🔍 '{topic}' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)\n")

    try:
        crew = NewsAutomationCrew(topic)
        crew_output = crew.kickoff()
        result = crew_output.raw  # CrewOutput 객체에서 텍스트 추출

        return result

    except (ConnectionError, TimeoutError) as e:
        print("❌ 오류: 네트워크 연결에 실패했습니다.")
        print("해결 방법: 인터넷 연결을 확인하고 다시 시도하세요.")
        exit(1)

    except Exception as e:
        error_msg = str(e).lower()
        if "authentication" in error_msg or "api key" in error_msg or "unauthorized" in error_msg:
            print("❌ 오류: OpenAI API 인증에 실패했습니다.")
            print("해결 방법: .env 파일의 OPENAI_API_KEY가 올바른지 확인하세요.")
            print("\nAPI 키 확인: https://platform.openai.com/api-keys")
        else:
            print(f"❌ 오류: {str(e)}")
        exit(1)


def save_result(result, topic):
    """
    결과를 마크다운 파일로 저장

    Args:
        result (str): 저장할 요약 결과
        topic (str): 뉴스 주제 (Empty State 검증용)

    Returns:
        str: 저장된 파일명
    """
    # Empty State 검증: 결과가 비어있거나 너무 짧은 경우
    if not result or "뉴스를 찾을 수 없" in result or len(result) < 100:
        print(f"\n⚠️ 경고: '{topic}'에 대한 뉴스를 찾을 수 없습니다.")
        print("\n💡 다음을 시도해보세요:")
        print("  - 주제를 더 구체적으로 입력 (예: '삼성전자' → '삼성전자 실적')")
        print("  - 다른 키워드나 영문으로 시도")
        print("  - 철자를 확인")
        exit(0)

    # 타임스탬프 파일명 생성
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"summary_report_{timestamp}.md"

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(result)
        return filename

    except IOError as e:
        print("❌ 오류: 리포트 파일 저장에 실패했습니다.")
        print("해결 방법: 현재 디렉토리에 쓰기 권한이 있는지 확인하세요.")
        exit(1)


def main():
    """
    메인 실행 함수
    """
    # 환경변수 로드
    load_dotenv()

    # API 키 검증
    validate_api_keys()

    # 사용자 입력
    topic = get_user_input()

    # Crew 실행
    result = run_crew(topic)

    # 결과 출력
    print("\n" + "=" * 50)
    print(result)
    print("=" * 50 + "\n")

    # 파일 저장
    filename = save_result(result, topic)
    print(f"✅ 요약이 완료되었습니다. {filename} 파일을 확인하세요.")


if __name__ == "__main__":
    main()
