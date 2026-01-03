# CrewAI 뉴스 요약 봇

주제를 입력하면 최신 뉴스를 자동으로 검색하고 한국어로 요약해주는 CLI 도구입니다.

CrewAI 프레임워크를 활용한 멀티 에이전트 시스템으로, Researcher와 Writer 에이전트가 협력하여 작업을 수행합니다.

## 필수 요구사항

- Python 3.10 이상
- OpenAI API 키
- Serper API 키

## 설치 방법

### 1. 저장소 클론
```bash
git clone <repo-url>
cd crewai-news-bot
```

### 2. 가상환경 생성 및 활성화
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows
```

### 3. 의존성 설치
```bash
pip install -r requirements.txt
```

## API 키 설정

### 1. .env 파일 생성
```bash
cp .env.example .env
```

### 2. .env 파일 편집
텍스트 에디터로 `.env` 파일을 열어 다음 내용을 입력하세요:
```
OPENAI_API_KEY=sk-your-actual-key-here
SERPER_API_KEY=your-actual-key-here
```

### 3. API 키 발급 방법

#### OpenAI API 키
1. https://platform.openai.com/api-keys 접속
2. 계정 로그인 또는 회원가입
3. "+ Create new secret key" 클릭
4. 생성된 키를 복사하여 `.env` 파일에 붙여넣기

#### Serper API 키
1. https://serper.dev/api-key 접속
2. 구글 계정으로 로그인
3. API Key 복사
4. `.env` 파일에 붙여넣기

## 실행 방법

### 방법 1: 웹 UI (추천)

```bash
python web.py
```

브라우저에서 `http://localhost:5000` 접속

**웹 UI 기능**
- 🎨 직관적인 UI로 주제 입력
- 📊 실시간 진행 상황 모니터링
- 📚 히스토리: 과거 리포트 목록 및 조회
- 📱 반응형 디자인 (모바일 지원)
- 💡 추천 주제 버튼으로 빠른 시작

### 방법 2: CLI (명령줄)

```bash
python main.py
```

### 사용 예시

```
$ python main.py
요약할 뉴스 주제를 입력하세요 (예: 삼성전자 주가, AI 트렌드): AI 트렌드
🔍 'AI 트렌드' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)

[CrewAI 진행 상황 표시...]

==================================================
# AI 트렌드 뉴스 요약

📅 생성일시: 2026-01-03 15:30:45
🔍 검색된 뉴스: 5개

---

## 📰 뉴스 목록
...
==================================================

✅ 요약이 완료되었습니다. summary_report_20260103_153045.md 파일을 확인하세요.
```

## 출력 결과

- 터미널에 요약 결과가 출력됩니다
- `summary_report_YYYYMMDD_HHMMSS.md` 형식의 마크다운 파일이 생성됩니다
- 파일에는 다음 내용이 포함됩니다:
  - 각 뉴스의 제목, 출처 URL, 요약
  - 전체 뉴스를 종합한 분석
  - 이모지 및 섹션 구분자로 가독성 향상

## 제약사항 및 비용

### API 사용 제한
- **Serper API 무료 플랜**: 월 2,500회 제한
- 무료 플랜 초과 시 유료 플랜 전환 필요

### 예상 비용 (OpenAI API)
- **gpt-4o-mini 모델 사용**: 요약 1회당 약 $0.005~0.02
- **월 예상 비용**: 일 5회 사용 시 약 $1~3
- **권장 설정**: OpenAI 대시보드에서 Usage Limits 설정 (예: 월 $10 상한)
  - https://platform.openai.com/account/limits 에서 설정 가능

### 스크래핑 제약
- 일부 웹사이트는 robots.txt로 스크래핑을 차단할 수 있습니다
- 이 경우 해당 링크는 건너뛰고 계속 진행됩니다

## 에러 해결

### "OPENAI_API_KEY가 설정되지 않았습니다"
- `.env` 파일이 존재하는지 확인
- `.env` 파일에 `OPENAI_API_KEY=sk-...` 형식으로 입력되어 있는지 확인
- API 키에 공백이나 따옴표가 없는지 확인

### "OpenAI API 인증에 실패했습니다"
- API 키가 올바른지 확인 (https://platform.openai.com/api-keys)
- API 키가 만료되지 않았는지 확인
- OpenAI 계정에 크레딧이 있는지 확인

### "네트워크 연결에 실패했습니다"
- 인터넷 연결 상태 확인
- 방화벽 설정 확인
- VPN 사용 시 VPN 연결 상태 확인

### "뉴스를 찾을 수 없습니다"
- 주제를 더 구체적으로 입력 (예: "삼성전자" → "삼성전자 실적 발표")
- 다른 키워드나 영문으로 시도
- 철자 확인

## 기술 스택

- **CrewAI**: 멀티 에이전트 오케스트레이션 프레임워크
- **OpenAI GPT-4o-mini**: 비용 효율적인 언어 모델
- **Serper API**: Google 검색 API
- **Python 3.10+**: 프로그래밍 언어

## 라이선스

MIT License

## 기여

이슈 및 풀 리퀘스트를 환영합니다!
