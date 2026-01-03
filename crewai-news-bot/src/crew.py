"""
CrewAI 기반 뉴스 요약 봇

주제를 입력받아 최신 뉴스를 검색하고 한국어로 요약하는 멀티 에이전트 시스템
"""

from crewai import Agent, Task, Crew, Process
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from langchain_openai import ChatOpenAI


class NewsAutomationCrew:
    """
    뉴스 자동화 Crew 클래스

    Researcher와 Writer 에이전트를 사용하여 주제별 뉴스를 검색하고 요약합니다.
    """

    def __init__(self, topic: str):
        """
        Args:
            topic (str): 검색할 뉴스 주제 (예: "삼성전자 주가", "AI 트렌드")
        """
        self.topic = topic

        # LLM 설정: gpt-4o-mini 사용 (비용 효율성)
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7
        )

        # 에이전트 및 태스크 초기화
        self.researcher = self._create_researcher()
        self.writer = self._create_writer()
        self.research_task = self._create_research_task()
        self.writing_task = self._create_writing_task()

        # Crew 생성
        self.crew = Crew(
            agents=[self.researcher, self.writer],
            tasks=[self.research_task, self.writing_task],
            process=Process.sequential,
            verbose=True  # 사용자에게 진행 상황 실시간 표시
        )

    def _create_researcher(self) -> Agent:
        """
        뉴스 검색 및 스크래핑 에이전트 생성

        Returns:
            Agent: Researcher 에이전트
        """
        return Agent(
            role='Senior News Researcher',
            goal=f'{self.topic}에 관련된 최신 뉴스만을 집중적으로 검색하고 수집',
            backstory=f'당신은 {self.topic} 분야의 최고 전문가입니다. '
                      f'엉뚱한 정보는 거르고 핵심 정보만 찾아냅니다.',
            tools=[SerperDevTool(), ScrapeWebsiteTool()],
            llm=self.llm,  # LLM 명시적 지정
            verbose=True
        )

    def _create_writer(self) -> Agent:
        """
        한국어 요약 리포트 작성 에이전트 생성

        Returns:
            Agent: Writer 에이전트
        """
        return Agent(
            role='News Summary Writer',
            goal=f'{self.topic}에 대한 뉴스를 바탕으로 한국어 마크다운 리포트 작성',
            backstory=f'{self.topic} 관련 정보를 비전문가도 이해하기 쉽게 '
                      f'한국어로 요약합니다.',
            llm=self.llm,  # LLM 명시적 지정
            verbose=True
        )

    def _create_research_task(self) -> Task:
        """
        뉴스 검색 태스크 생성

        Returns:
            Task: Research Task
        """
        return Task(
            description=f'{self.topic}과 관련된 최신 뉴스를 최소 5개 검색하세요. '
                       f'가능한 한 최근에 발행된 뉴스를 우선적으로 선택하고, '
                       f'각 링크의 본문을 스크래핑하세요.',
            expected_output='뉴스 제목, URL, 핵심 요약이 담긴 리스트. 최소 1개 이상 필수.',
            agent=self.researcher
        )

    def _create_writing_task(self) -> Task:
        """
        요약 리포트 작성 태스크 생성

        Returns:
            Task: Writing Task
        """
        return Task(
            description=f'''수집된 정보를 바탕으로 {self.topic} 뉴스 요약 보고서를 작성하세요.

형식 요구사항:
- 마크다운 형식
- 한국어로 작성
- 각 뉴스마다 제목, URL, 요약 포함
- 이모지 사용 (📅, 🔍, 📰, 🔗, 📝, 📊)
- 섹션 구분자(---)로 가독성 향상
''',
            expected_output='한국어 마크다운 형식의 뉴스 요약 리포트 (최소 500자)',
            context=[self.research_task],
            agent=self.writer
        )

    def kickoff(self):
        """
        Crew 실행

        Returns:
            CrewOutput: CrewAI 실행 결과 객체
                - .raw: 최종 결과 텍스트 (한국어 마크다운)
                - .tasks_output: 각 Task의 출력 리스트
        """
        return self.crew.kickoff()
