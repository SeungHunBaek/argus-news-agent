# Task List: CrewAI 기반 주제별 뉴스 요약 봇

## Relevant Files

### 생성할 파일
- `crewai-news-bot/requirements.txt` - Python 의존성 패키지 목록
- `crewai-news-bot/.env.example` - 환경변수 템플릿 파일
- `crewai-news-bot/.gitignore` - Git 무시 파일 목록
- `crewai-news-bot/src/__init__.py` - src 패키지 초기화 파일
- `crewai-news-bot/src/crew.py` - NewsAutomationCrew 클래스 구현
- `crewai-news-bot/main.py` - 프로그램 실행 진입점
- `crewai-news-bot/README.md` - 프로젝트 사용 설명서

### 생성될 파일 (실행 시)
- `crewai-news-bot/summary_report_YYYYMMDD_HHMMSS.md` - 요약 리포트 출력 파일

---

## Tasks

### - [ ] 0.0 프로젝트 초기 설정 및 브랜치 생성

#### - [ ] 0.1 프로젝트 디렉토리 생성 및 브랜치 생성
```bash
mkdir crewai-news-bot
cd crewai-news-bot
git init
git checkout -b feature/crewai-news-bot
```
- **검증**: `git branch` 실행 시 `feature/crewai-news-bot` 브랜치 확인

#### - [ ] 0.2 기본 디렉토리 구조 생성
```bash
mkdir src
```
- **검증**: `ls` 실행 시 `src` 폴더 존재 확인

---

### - [ ] 1.0 프로젝트 구조 및 환경 설정

#### - [ ] 1.1 Python 가상환경 생성 및 활성화
```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows
```
- **검증**: 터미널 프롬프트에 `(venv)` 표시 확인

#### - [ ] 1.2 requirements.txt 파일 작성
파일 내용:
```
crewai>=0.28.0
crewai-tools>=0.8.0
python-dotenv>=1.0.0
langchain-openai>=0.1.0
```
- **검증**: `cat requirements.txt` 실행 시 4개 패키지 확인

#### - [ ] 1.3 의존성 패키지 설치
```bash
pip install -r requirements.txt
```
- **검증**: `pip list | grep crewai` 실행 시 crewai 및 crewai-tools 표시

#### - [ ] 1.4 .env.example 파일 생성
파일 내용:
```
OPENAI_API_KEY=your-openai-api-key-here
SERPER_API_KEY=your-serper-api-key-here
```
- **검증**: `cat .env.example` 실행 시 2개 환경변수 템플릿 확인

#### - [ ] 1.5 .gitignore 파일 생성
파일 내용:
```
venv/
.env
.env.local
.env.*.local
__pycache__/
*.pyc
*.pyo
.DS_Store
summary_report_*.md
```
- **검증**: `cat .gitignore` 실행 시 `.env` 및 `.env.local` 포함 확인

#### - [ ] 1.6 src/__init__.py 파일 생성 (빈 파일)
```bash
touch src/__init__.py
```
- **검증**: `ls src/` 실행 시 `__init__.py` 존재 확인

---

### - [ ] 2.0 NewsAutomationCrew 클래스 구현 (Agents & Tasks)

#### - [ ] 2.1 src/crew.py 파일 생성 및 기본 구조 작성
- NewsAutomationCrew 클래스 선언
- `__init__(self, topic: str)` 메서드 작성 (topic 변수 저장)
- LLM 인스턴스 생성: `ChatOpenAI(model="gpt-4o-mini", temperature=0.7)`
- 필요한 import 문 추가:
  ```python
  from crewai import Agent, Task, Crew, Process
  from crewai_tools import SerperDevTool, ScrapeWebsiteTool
  from langchain_openai import ChatOpenAI
  ```
- **검증**: `python -c "from src.crew import NewsAutomationCrew"` 실행 시 오류 없음

#### - [ ] 2.2 Researcher Agent 구현
- **LLM 설정**: `self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)`
- Role: `'Senior News Researcher'`
- Goal: f-string 사용하여 `f'{self.topic}에 관련된 최신 뉴스만을 집중적으로 검색하고 수집'`
- Backstory: f-string 사용하여 `f'당신은 {self.topic} 분야의 최고 전문가입니다. 엉뚱한 정보는 거르고 핵심 정보만 찾아냅니다.'`
- Tools: `[SerperDevTool(), ScrapeWebsiteTool()]`
- **llm=self.llm** 파라미터 추가 (중요!)
- verbose=True 설정
- **검증**: 클래스 내 `self.researcher` 속성 확인 및 `llm` 파라미터 존재 확인

#### - [ ] 2.3 Writer Agent 구현
- Role: `'News Summary Writer'`
- Goal: f-string 사용하여 `f'{self.topic}에 대한 뉴스를 바탕으로 한국어 마크다운 리포트 작성'`
- Backstory: f-string 사용하여 `f'{self.topic} 관련 정보를 비전문가도 이해하기 쉽게 한국어로 요약합니다.'`
- **llm=self.llm** 파라미터 추가 (중요!)
- verbose=True 설정
- **검증**: 클래스 내 `self.writer` 속성 확인 및 `llm` 파라미터 존재 확인

#### - [ ] 2.4 Research Task 구현
- Description: f-string 사용하여 다음과 같이 작성:
  ```python
  f'{self.topic}과 관련된 최신 뉴스를 최소 5개 검색하세요. 가능한 한 최근에 발행된 뉴스를 우선적으로 선택하고, 각 링크의 본문을 스크래핑하세요.'
  ```
- Expected Output: `'뉴스 제목, URL, 핵심 요약이 담긴 리스트. 최소 1개 이상 필수.'`
- Agent: `self.researcher`
- **검증**: 클래스 내 `self.research_task` 속성 확인

#### - [ ] 2.5 Writing Task 구현
- Description: f-string 사용하여 다음과 같이 작성:
  ```python
  f'''수집된 정보를 바탕으로 {self.topic} 뉴스 요약 보고서를 작성하세요.

  형식 요구사항:
  - 마크다운 형식
  - 한국어로 작성
  - 각 뉴스마다 제목, URL, 요약 포함
  - 이모지 사용 (📅, 🔍, 📰, 🔗, 📝, 📊)
  - 섹션 구분자(---)로 가독성 향상
  '''
  ```
- Expected Output: `'한국어 마크다운 형식의 뉴스 요약 리포트 (최소 500자)'`
- Context: `[self.research_task]`
- Agent: `self.writer`
- **검증**: 클래스 내 `self.writing_task` 속성 확인

#### - [ ] 2.6 Crew 생성 및 kickoff 메서드 구현
- Crew 생성:
  ```python
  self.crew = Crew(
      agents=[self.researcher, self.writer],
      tasks=[self.research_task, self.writing_task],
      process=Process.sequential,
      verbose=True  # 중요: 사용자에게 진행 상황 표시
  )
  ```
- `kickoff()` 메서드 구현:
  ```python
  def kickoff(self):
      return self.crew.kickoff()  # CrewOutput 객체 반환
  ```
- **검증**: `NewsAutomationCrew("테스트").kickoff()` 호출 시 CrewOutput 객체 반환 확인 (API 키 없으면 에러 메시지 확인)

---

### - [ ] 3.0 메인 실행 파일 구현 (main.py)

#### - [ ] 3.1 main.py 파일 생성 및 기본 import 작성
- 필요한 import:
  ```python
  import os
  from datetime import datetime
  from dotenv import load_dotenv
  from src.crew import NewsAutomationCrew
  ```
- **검증**: `python main.py` 실행 시 import 오류 없음 (아직 로직 없음)

#### - [ ] 3.2 환경변수 로드 및 두 API 키 모두 검증
- `load_dotenv()` 호출
- OPENAI_API_KEY, SERPER_API_KEY **둘 다** 존재 여부 확인
- OPENAI_API_KEY 없을 경우:
  ```python
  if not os.getenv("OPENAI_API_KEY"):
      print("❌ 오류: OPENAI_API_KEY가 설정되지 않았습니다.")
      print("해결 방법: .env 파일에 OPENAI_API_KEY=your-key-here 를 추가하세요.")
      print("\nAPI 키 발급: https://platform.openai.com/api-keys")
      exit(1)
  ```
- SERPER_API_KEY 없을 경우:
  ```python
  if not os.getenv("SERPER_API_KEY"):
      print("❌ 오류: SERPER_API_KEY가 설정되지 않았습니다.")
      print("해결 방법: .env 파일에 SERPER_API_KEY=your-key-here 를 추가하세요.")
      print("\nAPI 키 발급: https://serper.dev/api-key")
      exit(1)
  ```
- **검증**: .env 파일 없이 실행 시 두 API 키 모두에 대한 에러 메시지 출력 확인

#### - [ ] 3.3 사용자 입력 받기 구현
- `input()` 함수로 주제 입력받기:
  ```python
  topic = input("요약할 뉴스 주제를 입력하세요 (예: 삼성전자 주가, AI 트렌드): ").strip()
  ```
- 빈 입력 검증:
  ```python
  if not topic:
      print("❌ 오류: 주제를 입력해주세요.")
      exit(1)
  ```
- **검증**: 빈 입력 시 에러 메시지 출력 확인

#### - [ ] 3.4 Crew 실행 및 로딩 메시지 출력
- 실행 전 메시지: `print(f"🔍 '{topic}' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)")`
- NewsAutomationCrew 인스턴스 생성 및 kickoff 호출
- **중요**: CrewOutput 객체 반환되므로 `.raw` 속성으로 텍스트 추출:
  ```python
  crew_output = crew.kickoff()
  result = crew_output.raw  # 최종 텍스트 추출
  ```
- **검증**: 실행 시 로딩 메시지 출력 및 verbose 진행 상황 표시 확인

#### - [ ] 3.5 결과 터미널 출력 구현
- `print("\n" + "="*50)`
- `print(result)`  # crew_output.raw의 값
- `print("="*50 + "\n")`
- **검증**: 결과가 터미널에 정상 출력되는지 확인

#### - [ ] 3.6 타임스탬프 파일명으로 저장 구현
- 타임스탬프 생성: `datetime.now().strftime("%Y%m%d_%H%M%S")`
- 파일명: `f"summary_report_{timestamp}.md"`
- 파일 저장 및 성공 메시지:
  ```python
  with open(filename, "w", encoding="utf-8") as f:
      f.write(result)
  print(f"✅ 요약이 완료되었습니다. {filename} 파일을 확인하세요.")
  ```
- **검증**: 실행 후 `summary_report_YYYYMMDD_HHMMSS.md` 파일 생성 확인

---

### - [ ] 4.0 에러 처리 및 사용자 메시지 개선

#### - [ ] 4.1 API 인증 오류 처리 추가
- try-except 블록으로 crew.kickoff() 감싸기
- `AuthenticationError` 또는 유사 예외 처리:
  ```python
  except Exception as e:
      error_msg = str(e).lower()
      if "authentication" in error_msg or "api key" in error_msg or "unauthorized" in error_msg:
          print("❌ 오류: OpenAI API 인증에 실패했습니다.")
          print("해결 방법: .env 파일의 OPENAI_API_KEY가 올바른지 확인하세요.")
          print("\nAPI 키 확인: https://platform.openai.com/api-keys")
      else:
          print(f"❌ 오류: {str(e)}")
      exit(1)
  ```
- **검증**: 잘못된 API 키로 실행 시 친화적 메시지 + URL 출력

#### - [ ] 4.2 네트워크 오류 처리 추가
- ConnectionError, TimeoutError 등 예외 처리:
  ```python
  except (ConnectionError, TimeoutError) as e:
      print("❌ 오류: 네트워크 연결에 실패했습니다.")
      print("해결 방법: 인터넷 연결을 확인하고 다시 시도하세요.")
      exit(1)
  ```
- **검증**: 네트워크 차단 상태에서 실행 시 메시지 확인 (선택)

#### - [ ] 4.3 파일 저장 오류 처리 추가
- 파일 쓰기 try-except 추가:
  ```python
  try:
      with open(filename, "w", encoding="utf-8") as f:
          f.write(result)
  except IOError as e:
      print("❌ 오류: 리포트 파일 저장에 실패했습니다.")
      print("해결 방법: 현재 디렉토리에 쓰기 권한이 있는지 확인하세요.")
      exit(1)
  ```
- **검증**: 읽기 전용 디렉토리에서 실행 시 메시지 확인 (선택)

#### - [ ] 4.4 Empty State 처리 추가 (검색 결과 0개)
- 결과 검증 로직 추가 (result가 비어있거나 "뉴스를 찾을 수 없"을 포함하는 경우):
  ```python
  if not result or "뉴스를 찾을 수 없" in result or len(result) < 100:
      print(f"\n⚠️ 경고: '{topic}'에 대한 뉴스를 찾을 수 없습니다.")
      print("\n💡 다음을 시도해보세요:")
      print("  - 주제를 더 구체적으로 입력 (예: '삼성전자' → '삼성전자 실적')")
      print("  - 다른 키워드나 영문으로 시도")
      print("  - 철자를 확인")
      exit(0)
  ```
- **검증**: 희귀한 키워드로 테스트 시 경고 메시지 확인

---

### - [ ] 5.0 테스트 및 검증

#### - [ ] 5.1 Error State 테스트 - OPENAI_API_KEY 누락
- .env 파일에서 OPENAI_API_KEY 제거 또는 주석 처리
- **검증 체크리스트**:
  - [ ] "❌ 오류: OPENAI_API_KEY가 설정되지 않았습니다." 메시지 출력
  - [ ] API 키 발급 URL 출력
  - [ ] 프로그램 즉시 종료 (exit code 1)

#### - [ ] 5.2 Error State 테스트 - SERPER_API_KEY 누락
- .env 파일에서 SERPER_API_KEY 제거 또는 주석 처리
- **검증 체크리스트**:
  - [ ] "❌ 오류: SERPER_API_KEY가 설정되지 않았습니다." 메시지 출력
  - [ ] API 키 발급 URL 출력
  - [ ] 프로그램 즉시 종료 (exit code 1)

#### - [ ] 5.3 빈 입력 테스트
- 주제 입력 프롬프트에서 엔터만 입력
- **검증**: "❌ 오류: 주제를 입력해주세요." 메시지 출력

#### - [ ] 5.4 Error State 테스트 - 잘못된 API 키
- .env에 임의의 잘못된 키 입력 (예: `OPENAI_API_KEY=sk-invalid-key`)
- **검증 체크리스트**:
  - [ ] "❌ 오류: OpenAI API 인증에 실패했습니다." 메시지 출력
  - [ ] API 키 확인 URL 출력

#### - [ ] 5.5 Happy Path 테스트 - 정상 주제 입력
- 테스트 주제: "AI 트렌드" 또는 "삼성전자"
- 실행: `python main.py`
- **검증 체크리스트**:
  - [ ] 로딩 메시지 출력 ("🔍 'AI 트렌드' 관련 뉴스를 검색하고 있습니다...")
  - [ ] CrewAI verbose 출력으로 진행 상황 실시간 표시
  - [ ] 한국어 마크다운 리포트 생성
  - [ ] `summary_report_YYYYMMDD_HHMMSS.md` 파일 생성
  - [ ] 파일 내용이 최소 500자 이상
  - [ ] 각 뉴스에 제목, URL, 요약 포함
  - [ ] 이모지 (📅, 🔍, 📰 등) 포함
  - [ ] 섹션 구분자 (---) 포함

#### - [ ] 5.6 Empty State 테스트 - 결과 없는 주제
- 테스트 주제: "존재하지않는키워드12345xyz"
- **검증 체크리스트**:
  - [ ] "⚠️ 경고: '존재하지않는키워드12345xyz'에 대한 뉴스를 찾을 수 없습니다." 출력
  - [ ] 제안사항 3가지 출력
  - [ ] 프로그램 정상 종료 (exit code 0)

#### - [ ] 5.7 실행 시간 측정
- `time python main.py` 실행 (주제: "삼성전자")
- **검증**: 전체 실행 시간 60초 이내 (네트워크 정상 시)

#### - [ ] 5.8 마크다운 파일 렌더링 테스트
- 생성된 `.md` 파일을 VSCode, Typora 등에서 열기
- **검증 체크리스트**:
  - [ ] 깨진 문자 없이 정상 렌더링
  - [ ] 이모지 정상 표시
  - [ ] 링크 클릭 가능
  - [ ] 섹션 구분 명확

---

### - [ ] 6.0 문서화 및 정리

#### - [ ] 6.1 README.md 작성
파일 내용 포함 사항:

**1. 프로젝트 설명**
```markdown
# CrewAI 뉴스 요약 봇

주제를 입력하면 최신 뉴스를 자동으로 검색하고 한국어로 요약해주는 CLI 도구입니다.
```

**2. 필수 요구사항**
- Python 3.10 이상
- OpenAI API 키
- Serper API 키

**3. 설치 방법**
```bash
# 1. 저장소 클론
git clone <repo-url>
cd crewai-news-bot

# 2. 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows

# 3. 의존성 설치
pip install -r requirements.txt
```

**4. API 키 설정 방법**
```bash
# .env 파일 생성
cp .env.example .env

# .env 파일을 열어 API 키 입력
# OPENAI_API_KEY=sk-your-key-here
# SERPER_API_KEY=your-key-here
```

**API 키 발급 링크:**
- OpenAI: https://platform.openai.com/api-keys
- Serper: https://serper.dev/api-key

**5. 실행 방법**
```bash
python main.py
```

**6. 사용 예시**
```
$ python main.py
요약할 뉴스 주제를 입력하세요 (예: 삼성전자 주가, AI 트렌드): AI 트렌드
🔍 'AI 트렌드' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)
...
✅ 요약이 완료되었습니다. summary_report_20260103_153045.md 파일을 확인하세요.
```

**7. 제약사항 및 비용**
- Serper API 무료 플랜: 월 2,500회 제한
- OpenAI API 비용: 요약 1회당 약 $0.005~0.02
- 월 예상 비용: 일 5회 사용 시 약 $1~3
- **권장**: OpenAI 계정에서 Usage Limits 설정 (월 $10 상한)

- **검증**: `cat README.md` 실행 시 위 7가지 섹션 모두 포함 확인

#### - [ ] 6.2 코드 주석 추가 (crew.py, main.py)
- 각 클래스/함수에 docstring 추가 (한국어 또는 영어)
- 복잡한 로직에 인라인 주석 추가
- **중요 포인트 주석**:
  - LLM 모델 선택 이유 (gpt-4o-mini: 비용 효율성)
  - CrewOutput.raw 사용 이유
  - verbose=True 사용 이유
- **검증**: 주석이 없는 public 메서드가 없는지 확인

#### - [ ] 6.3 불필요한 디버그 로그 제거
- `print()` 디버그 문 제거 (사용자 메시지는 유지)
- **검증**: 코드 내 "test", "debug", "TODO" 문자열 검색 시 결과 없음

#### - [ ] 6.4 최종 코드 정리 및 포맷팅
- PEP 8 스타일 가이드 준수 확인
- 불필요한 import 제거
- 줄 길이 79자 이하 (docstring은 72자 이하)
- **검증**: `flake8 .` 또는 `black --check .` 실행 (선택)

#### - [ ] 6.5 Git 커밋 및 푸시
```bash
git add .
git commit -m "feat: CrewAI 기반 주제별 뉴스 요약 봇 구현

- NewsAutomationCrew 클래스 (Researcher, Writer 에이전트)
- gpt-4o-mini 모델 사용으로 비용 최적화
- 주제 기반 동적 뉴스 검색 및 한국어 요약
- 타임스탬프 파일명으로 마크다운 저장
- 두 API 키 사전 검증 및 포괄적 에러 처리
- CrewOutput.raw 처리 및 verbose 모드 활성화
- Empty State 처리 (검색 결과 0개 시)
- 개선된 마크다운 출력 (이모지, 섹션 구분)
- README 및 환경 설정 가이드 포함
- API 키 발급 URL 안내

🚀 Generated with [Claude Code](https://claude.com/claude-code)

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"
```
- **검증**: `git log` 실행 시 커밋 확인

#### - [ ] 6.6 최종 검증 - 새 환경에서 재설치 테스트
- 가상환경 삭제 후 재생성:
  ```bash
  deactivate  # 가상환경 비활성화
  rm -rf venv
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  python main.py
  ```
- **검증 체크리스트**:
  - [ ] README 대로 따라 했을 때 오류 없이 설치
  - [ ] 의존성 패키지 모두 정상 설치
  - [ ] 프로그램 정상 실행
  - [ ] API 키 누락 시 친화적 에러 메시지 출력
  - [ ] 정상 주제 입력 시 요약 완료

---

## 완료 기준

모든 체크박스가 완료되고, 다음 조건을 만족하면 프로젝트 완료:

1. ✅ 두 API 키 모두 사전 검증 (에러 메시지 + 발급 URL)
2. ✅ "AI 트렌드" 주제로 실행 시 60초 이내 요약 완료
3. ✅ 생성된 마크다운 파일이 500자 이상, 제목/URL/요약 포함, 이모지 포함
4. ✅ CrewOutput.raw로 텍스트 추출 정상 동작
5. ✅ Crew verbose=True로 진행 상황 실시간 표시
6. ✅ LLM 모델 gpt-4o-mini 명시적 지정
7. ✅ Empty State 처리 (검색 결과 0개 시 안내 메시지)
8. ✅ README.md에 API 키 발급 URL 포함
9. ✅ README 대로 따라 했을 때 신규 사용자도 실행 가능
10. ✅ Git에 커밋되고 코드가 정리됨

---

## 구현 순서 권장사항

**효율적인 테스트를 위해 다음 순서를 권장합니다:**

1. **환경 설정** (Task 0.0 ~ 1.0)
2. **단위 테스트 먼저** (Task 5.1, 5.2, 5.3) - API 비용 없이 검증
3. **핵심 로직 구현** (Task 2.0, 3.0)
4. **에러 처리** (Task 4.0)
5. **통합 테스트** (Task 5.4, 5.5, 5.6) - API 비용 발생
6. **문서화** (Task 6.0)
