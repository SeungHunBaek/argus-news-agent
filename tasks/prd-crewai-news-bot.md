# PRD: CrewAI 기반 주제별 뉴스 요약 봇

## 1. 소개 및 목표

### 문제 정의
사용자가 특정 주제(예: "삼성전자 주가", "AI 트렌드")에 대한 최신 뉴스를 매번 수동으로 검색하고 읽는 것은 시간이 많이 소요됩니다. 여러 출처의 정보를 종합하여 핵심만 파악하기도 어렵습니다.

### 목표
사용자가 **주제만 입력**하면, CrewAI 프레임워크를 활용하여 자동으로 최신 뉴스를 검색·스크래핑하고, 한국어로 요약된 마크다운 리포트를 생성하는 Python CLI 봇을 구축합니다.

## 2. 타겟 사용자

- **Primary**: 특정 키워드(기업, 기술, 이슈)에 대한 뉴스를 빠르게 파악하고 싶은 개발자, 리서처, 일반 사용자
- **Secondary**: 뉴스 큐레이션 자동화를 학습하려는 주니어 개발자

## 3. 사용자 스토리

1. **뉴스 검색 자동화**
   - As a 사용자, I want to 주제만 입력하면 자동으로 관련 뉴스를 검색하게 하고 싶다, so that 수동 검색 시간을 절약할 수 있다.

2. **한국어 요약 리포트 생성**
   - As a 사용자, I want to 영문 뉴스도 한국어로 요약된 결과를 받고 싶다, so that 빠르게 내용을 파악할 수 있다.

3. **파일 저장 및 재활용**
   - As a 사용자, I want to 요약 결과를 마크다운 파일로 저장하고 싶다, so that 나중에 다시 참고하거나 공유할 수 있다.

## 4. 기능 요구사항 및 수락 기준

### FR-1: 프로젝트 환경 설정
**요구사항**
- Python 가상환경(venv) 사용
- 필수 패키지: `crewai`, `crewai-tools`, `python-dotenv`, `langchain-openai`
- `requirements.txt` 파일 생성
- `.env` 템플릿 제공 (OPENAI_API_KEY, SERPER_API_KEY)

**수락 기준**
- Given: 프로젝트를 클론했을 때
- When: `python -m venv venv && source venv/bin/activate && pip install -r requirements.txt` 실행 시
- Then: 모든 패키지가 오류 없이 설치되고, import 가능해야 함

### FR-2: 주제 입력 및 동적 적용
**요구사항**
- `main.py` 실행 시 사용자에게 주제 입력 프롬프트 표시
- 입력받은 주제(`topic`)를 `NewsAutomationCrew` 클래스에 전달
- 에이전트와 태스크의 Role, Goal, Description에 `{topic}` 변수 동적 삽입

**수락 기준**
- Given: 사용자가 "삼성전자 주가"를 입력했을 때
- When: Crew가 실행되면
- Then: Researcher의 Goal에 "삼성전자 주가에 관련된 최신 뉴스만을 집중적으로 검색"이 포함되어야 함

### FR-3: 뉴스 검색 및 스크래핑 (Researcher Agent)
**요구사항**
- Role: 'Senior News Researcher'
- Tools: `SerperDevTool`, `ScrapeWebsiteTool`
- Task: 입력된 주제에 대해 **최신 뉴스 최소 5개 검색** (기간 제한 없음, 단 가능한 한 최근 뉴스 우선)
- 각 링크의 본문 스크래핑
- **LLM**: `gpt-4o-mini` 모델 사용 (비용 효율성)

**수락 기준**
- Given: 유효한 SERPER_API_KEY가 설정되었을 때
- When: Research Task 실행 시
- Then: 최소 1개 이상의 뉴스 제목, URL, 핵심 요약이 포함된 데이터 반환

### FR-4: 한국어 요약 리포트 작성 (Writer Agent)
**요구사항**
- Role: 'News Summary Writer'
- Goal: 수집된 뉴스를 바탕으로 한국어 마크다운 리포트 작성
- Context: Research Task의 출력 사용
- **LLM**: `gpt-4o-mini` 모델 사용

**수락 기준**
- Given: Research Task가 3개의 뉴스를 수집했을 때
- When: Writing Task 실행 시
- Then: 각 뉴스의 제목, 링크, 요약이 마크다운 형식으로 작성되고, 한국어로 작성되어야 함

### FR-5: 결과 출력 및 파일 저장
**요구사항**
- 터미널에 최종 요약 결과 출력
- `summary_report_{timestamp}.md` 형식으로 파일 저장 (예: `summary_report_20260103_153045.md`)
- 타임스탬프 형식: `YYYYMMDD_HHMMSS`
- **CrewOutput 객체 처리**: `kickoff()`는 `CrewOutput` 반환하므로 `.raw` 속성으로 텍스트 추출

**수락 기준**
- Given: Crew가 성공적으로 실행되었을 때
- When: 프로그램 종료 시
- Then: 터미널에 결과가 출력되고, 타임스탬프가 포함된 `.md` 파일이 생성되어야 함

### FR-6: API 키 검증 및 에러 처리
**요구사항**
- **두 API 키 모두 사전 검증**: OPENAI_API_KEY, SERPER_API_KEY
- API 키 누락/오류 시 사용자 친화적 에러 메시지 출력
- 네트워크 오류 시 재시도 없이 명확한 에러 메시지
- 검색 결과 0개 시 프로그램 종료 및 안내 메시지
- 스크래핑 실패 시 해당 링크 건너뛰고 계속 진행

**수락 기준**
- Given: OPENAI_API_KEY가 .env에 없을 때
- When: `main.py` 실행 시
- Then: "❌ 오류: OPENAI_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요." 메시지 출력 후 종료

- Given: SERPER_API_KEY가 .env에 없을 때
- When: `main.py` 실행 시
- Then: "❌ 오류: SERPER_API_KEY가 설정되지 않았습니다." 메시지 출력 후 종료

- Given: 검색 결과가 0개일 때
- When: Research Task 완료 시
- Then: "⚠️ 경고: '{topic}'에 대한 뉴스를 찾을 수 없습니다." 출력 후 종료

## 5. UI/UX 상태 및 에러 처리

### Happy Path (정상 흐름)
1. 사용자가 `python main.py` 실행
2. "요약할 뉴스 주제를 입력하세요 (예: 삼성전자 주가, AI 트렌드): " 프롬프트 표시
3. 사용자가 "AI 트렌드" 입력
4. "🔍 'AI 트렌드' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)" 메시지 출력
5. CrewAI Researcher가 뉴스 검색 및 스크래핑 (진행 상황 verbose 출력)
6. "✍️ 요약 리포트를 작성하고 있습니다..." 메시지 출력
7. CrewAI Writer가 한국어 마크다운 리포트 생성
8. 터미널에 결과 출력
9. `summary_report_20260103_153045.md` 파일 생성
10. "✅ 요약이 완료되었습니다. summary_report_20260103_153045.md 파일을 확인하세요." 메시지

### Empty State (결과 없음)
- 검색 결과가 0개일 때:
  ```
  ⚠️ 경고: '{topic}'에 대한 뉴스를 찾을 수 없습니다.

  💡 다음을 시도해보세요:
  - 주제를 더 구체적으로 입력 (예: "삼성전자" → "삼성전자 실적")
  - 다른 키워드나 영문으로 시도
  - 철자를 확인
  ```
  프로그램 종료 (exit code 0)

### Loading State (처리 중)
- Research Task 진행 중: "🔍 '{topic}' 관련 뉴스를 검색하고 있습니다... (최대 60초 소요)"
- Writing Task 진행 중: "✍️ 요약 리포트를 작성하고 있습니다..."
- CrewAI verbose=True로 상세 진행 상황 실시간 출력

### Error State (에러 발생)
1. **OPENAI_API_KEY 누락**
   ```
   ❌ 오류: OPENAI_API_KEY가 설정되지 않았습니다.
   해결 방법: .env 파일에 OPENAI_API_KEY=your-key-here 를 추가하세요.

   API 키 발급: https://platform.openai.com/api-keys
   ```

2. **SERPER_API_KEY 누락**
   ```
   ❌ 오류: SERPER_API_KEY가 설정되지 않았습니다.
   해결 방법: .env 파일에 SERPER_API_KEY=your-key-here 를 추가하세요.

   API 키 발급: https://serper.dev/api-key
   ```

3. **API 키 오류 (잘못된 키)**
   ```
   ❌ 오류: OpenAI API 인증에 실패했습니다.
   해결 방법: .env 파일의 OPENAI_API_KEY가 올바른지 확인하세요.

   API 키 확인: https://platform.openai.com/api-keys
   ```

4. **네트워크 오류**
   ```
   ❌ 오류: 네트워크 연결에 실패했습니다.
   해결 방법: 인터넷 연결을 확인하고 다시 시도하세요.
   ```

5. **파일 저장 실패**
   ```
   ❌ 오류: 리포트 파일 저장에 실패했습니다.
   해결 방법: 현재 디렉토리에 쓰기 권한이 있는지 확인하세요.
   ```

## 6. 데이터 및 인터페이스 변경

### 파일 구조
```
crewai-news-bot/
├── .env                    # API 키 설정 (gitignore)
├── .env.example            # 환경변수 템플릿
├── requirements.txt        # 의존성 패키지
├── main.py                 # 실행 진입점
├── src/
│   ├── __init__.py
│   └── crew.py             # NewsAutomationCrew 클래스
└── summary_report_*.md     # 생성된 리포트 파일들
```

### 환경 변수 (.env)
```
OPENAI_API_KEY=sk-...
SERPER_API_KEY=...
```

### NewsAutomationCrew 클래스 인터페이스
```python
from crewai import CrewOutput

class NewsAutomationCrew:
    def __init__(self, topic: str):
        """
        Args:
            topic (str): 검색할 뉴스 주제 (예: "삼성전자 주가")
        """

    def kickoff(self) -> CrewOutput:
        """
        Returns:
            CrewOutput: CrewAI 실행 결과 객체
                - .raw: 최종 결과 텍스트 (한국어 마크다운)
                - .tasks_output: 각 Task의 출력 리스트
        """
```

### 출력 데이터 형식 (마크다운)
```markdown
# {topic} 뉴스 요약

📅 생성일시: 2026-01-03 15:30:45
🔍 검색된 뉴스: 5개

---

## 📰 뉴스 목록

### 1. [뉴스 제목]
- 🔗 **출처**: [뉴스 URL]
- 📝 **요약**: 핵심 내용 2-3문장

### 2. [뉴스 제목]
- 🔗 **출처**: [뉴스 URL]
- 📝 **요약**: 핵심 내용 2-3문장

...

---

## 📊 종합 분석
전체 뉴스를 종합한 2-3 문단의 요약
```

## 7. 비목표 (Out of Scope)

명시적으로 이번 구현에서 **제외**하는 기능:

- ❌ 뉴스 결과 캐싱 (같은 주제 재검색 시 재사용)
- ❌ 다국어 지원 (한국어 외 언어 요약)
- ❌ 웹 UI 또는 REST API 서버
- ❌ 데이터베이스 저장 (모든 결과는 마크다운 파일로만 저장)
- ❌ 사용자 인증 및 권한 관리
- ❌ 뉴스 감성 분석 또는 카테고리 분류
- ❌ 이메일/슬랙 등 외부 서비스 연동
- ❌ 스케줄링 (cron job 등)
- ❌ 실시간 검색 결과 개수 카운팅 (CrewAI 아키텍처상 Task 중간 개입 어려움)

## 8. 기술 고려사항

### 기술 스택
- **언어**: Python 3.10+
- **프레임워크**: CrewAI (멀티 에이전트 오케스트레이션)
- **LLM**: OpenAI GPT-4o-mini (비용 효율적, langchain-openai)
- **검색 API**: Serper Dev Tool (Google 검색)
- **스크래핑**: crewai-tools의 ScrapeWebsiteTool

### 의존성 (requirements.txt)
```
crewai>=0.28.0
crewai-tools>=0.8.0
python-dotenv>=1.0.0
langchain-openai>=0.1.0
```

### 보안 고려사항
- API 키는 반드시 `.env` 파일에 저장하고 `.gitignore`에 추가
- `.env.example` 파일로 템플릿 제공
- `.env.local`, `.env.*.local` 등도 gitignore에 추가 (다중 환경 대응)
- 코드에 하드코딩된 API 키 절대 금지

### 제약사항
- **Serper API 무료 플랜**: 월 2,500회 제한
- **OpenAI API 비용**:
  - gpt-4o-mini 사용 시 요약 1회당 약 $0.005~0.02 (5~20 토큰)
  - 월 예상 비용: 일 5회 사용 시 약 $1~3
  - **권장**: OpenAI 계정에서 Usage Limits 설정 (예: 월 $10 상한)
- 스크래핑 가능 여부는 사이트의 robots.txt에 따라 다름

### 에러 복구 전략
- API 호출 실패 시 재시도 없음 (명확한 에러 메시지만 출력)
- 스크래핑 실패 시 해당 항목 건너뛰고 계속 진행 (CrewAI가 자동 처리)
- 검색 결과 0개 시 프로그램 종료 (Empty State 메시지)

### CrewAI 아키텍처 특성
- **Agent 자율성**: 각 Agent는 독립적으로 동작하며, Task 실행 중 외부 개입 불가
- **Task Context**: 이전 Task의 출력은 자동으로 다음 Task의 Context로 전달
- **Verbose 출력**: `verbose=True` 설정 시 Agent 사고 과정, Tool 사용 내역 실시간 출력
- **결과 형식**: `kickoff()`는 `CrewOutput` 객체 반환, `.raw`로 최종 텍스트 접근

## 9. 성공 지표

### 필수 조건
- ✅ 코드 실행 시 예외 발생 없이 완료
- ✅ 입력한 주제에 맞는 뉴스만 검색 (무관한 뉴스 0개)
- ✅ 최소 1개 이상의 뉴스 요약 성공
- ✅ 타임스탬프가 포함된 `.md` 파일 생성
- ✅ 두 API 키 모두 사전 검증

### 품질 지표
- ✅ 생성된 마크다운 리포트가 최소 500자 이상
- ✅ 각 뉴스마다 제목, URL, 요약 3가지 정보 모두 포함
- ✅ 전체 실행 시간 60초 이내 (네트워크 정상 시)
- ✅ 마크다운 파일에 이모지 및 섹션 구분자 포함 (가독성)

### 검증 방법
1. **API 키 검증 테스트**:
   - OPENAI_API_KEY 제거 → 친화적 에러 메시지 + API 키 발급 URL 출력
   - SERPER_API_KEY 제거 → 친화적 에러 메시지 + API 키 발급 URL 출력

2. **Happy Path 테스트**:
   - "AI 트렌드" 주제로 실행 → 5개 뉴스 요약 성공

3. **Empty State 테스트**:
   - "존재하지않는키워드12345xyz" 주제로 실행 → 경고 메시지 + 제안사항 출력 후 종료

4. **파일 검증**:
   - 생성된 `.md` 파일을 마크다운 뷰어로 열었을 때 깨짐 없이 정상 렌더링
   - 이모지, 링크, 섹션 구분 정상 표시

## 10. 참고사항

### CrewAI 핵심 개념
- **Agent**: 특정 역할(Role)과 목표(Goal)를 가진 자율적 실행 단위. LLM 기반으로 동작.
- **Task**: 에이전트가 수행할 구체적 작업 (Description, Expected Output, Context)
- **Process**: 태스크 실행 순서 (Sequential = 순차 실행, Hierarchical = 계층적 실행)
- **Tools**: 에이전트가 사용할 수 있는 외부 도구 (검색, 스크래핑, 계산 등)
- **CrewOutput**: `kickoff()` 반환 객체. `.raw` (최종 결과), `.tasks_output` (각 Task 출력) 포함

### 주의사항
- `{topic}` 변수는 반드시 f-string으로 포맷팅하여 Agent/Task에 전달
- Agent 생성 시 `llm` 파라미터 필수 지정 (예: `ChatOpenAI(model="gpt-4o-mini")`)
- Crew 생성 시 `verbose=True` 설정으로 사용자에게 진행 상황 표시
- `kickoff()` 결과는 `CrewOutput` 객체이므로 `.raw`로 텍스트 추출 필요
- Serper API는 Google 검색 결과를 JSON으로 반환 (직접 파싱 불필요)
- 검색 기간 제한은 Task Description에 명시하여 LLM이 최신 뉴스 선택하도록 유도
