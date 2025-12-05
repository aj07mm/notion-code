from django.core.management.base import BaseCommand
from quizzes.models import Quiz, Question, Option, User


class Command(BaseCommand):
    help = 'Seeds the database with AI Development quizzes'

    def handle(self, *args, **options):
        self.stdout.write('Seeding quizzes...')

        # Clear existing data
        Quiz.objects.all().delete()
        User.objects.all().delete()

        # Create sample users
        user1 = User.objects.create(
            name='John Doe',
            email='john@example.com'
        )
        user2 = User.objects.create(
            name='Jane Smith',
            email='jane@example.com'
        )

        self.stdout.write(self.style.SUCCESS(f'Created {User.objects.count()} users'))

        # Quiz 1: Agent Fundamentals
        quiz1 = Quiz.objects.create(
            title='Agent Fundamentals',
            description='Test your understanding of AI agent architecture, design patterns, and core concepts in autonomous systems.'
        )

        q1 = Question.objects.create(
            quiz=quiz1,
            text='What is the primary role of an AI agent in software systems?',
            explanation='AI agents act as autonomous decision-makers that perceive their environment, process information, and take actions to achieve specific goals without constant human intervention.',
            order=1
        )
        Option.objects.create(question=q1, text='To store data in databases', is_correct=False, order=1)
        Option.objects.create(question=q1, text='To autonomously perceive and act on its environment', is_correct=True, order=2)
        Option.objects.create(question=q1, text='To compile code faster', is_correct=False, order=3)
        Option.objects.create(question=q1, text='To replace all human developers', is_correct=False, order=4)

        q2 = Question.objects.create(
            quiz=quiz1,
            text='Which design pattern is commonly used for implementing agent decision-making?',
            explanation='The observe-orient-decide-act (OODA) loop is a foundational pattern in agent architecture, providing a continuous cycle of environmental awareness and response.',
            order=2
        )
        Option.objects.create(question=q2, text='Singleton pattern', is_correct=False, order=1)
        Option.objects.create(question=q2, text='Factory pattern', is_correct=False, order=2)
        Option.objects.create(question=q2, text='Observe-Orient-Decide-Act (OODA) loop', is_correct=True, order=3)
        Option.objects.create(question=q2, text='Observer pattern', is_correct=False, order=4)

        q3 = Question.objects.create(
            quiz=quiz1,
            text='What distinguishes a reactive agent from a deliberative agent?',
            explanation='Reactive agents respond immediately to environmental stimuli without internal modeling, while deliberative agents maintain an internal world model and plan future actions.',
            order=3
        )
        Option.objects.create(question=q3, text='Reactive agents use more memory', is_correct=False, order=1)
        Option.objects.create(question=q3, text='Reactive agents respond to immediate stimuli without planning', is_correct=True, order=2)
        Option.objects.create(question=q3, text='Deliberative agents are faster', is_correct=False, order=3)
        Option.objects.create(question=q3, text='There is no difference', is_correct=False, order=4)

        q4 = Question.objects.create(
            quiz=quiz1,
            text='What is a key challenge in multi-agent systems?',
            explanation='Coordination among agents is critical in multi-agent systems to prevent conflicts, ensure goal alignment, and optimize collective behavior.',
            order=4
        )
        Option.objects.create(question=q4, text='Installing Python packages', is_correct=False, order=1)
        Option.objects.create(question=q4, text='Coordination and communication between agents', is_correct=True, order=2)
        Option.objects.create(question=q4, text='Writing HTML', is_correct=False, order=3)
        Option.objects.create(question=q4, text='Database normalization', is_correct=False, order=4)

        q5 = Question.objects.create(
            quiz=quiz1,
            text='Which component is essential for an agent to maintain situational awareness?',
            explanation='Sensors (or perception mechanisms) are essential for agents to gather information about their environment, enabling informed decision-making and action.',
            order=5
        )
        Option.objects.create(question=q5, text='A graphical user interface', is_correct=False, order=1)
        Option.objects.create(question=q5, text='Sensors or perception mechanisms', is_correct=True, order=2)
        Option.objects.create(question=q5, text='A CSS framework', is_correct=False, order=3)
        Option.objects.create(question=q5, text='A mobile app', is_correct=False, order=4)

        q6 = Question.objects.create(
            quiz=quiz1,
            text='What is the purpose of a reward function in reinforcement learning agents?',
            explanation='The reward function guides agent learning by providing feedback signals that indicate desirable (positive) or undesirable (negative) outcomes, shaping the agent\'s behavior over time.',
            order=6
        )
        Option.objects.create(question=q6, text='To display user rewards on screen', is_correct=False, order=1)
        Option.objects.create(question=q6, text='To guide the agent toward desirable behaviors through feedback', is_correct=True, order=2)
        Option.objects.create(question=q6, text='To calculate employee bonuses', is_correct=False, order=3)
        Option.objects.create(question=q6, text='To encrypt data', is_correct=False, order=4)

        self.stdout.write(self.style.SUCCESS(f'Created quiz: {quiz1.title} with {quiz1.questions.count()} questions'))

        # Quiz 2: Prompt Engineering
        quiz2 = Quiz.objects.create(
            title='Prompt Engineering',
            description='Master the art and science of crafting effective prompts for Large Language Models, including techniques for clarity, context, and optimization.'
        )

        q1 = Question.objects.create(
            quiz=quiz2,
            text='What is the primary goal of prompt engineering?',
            explanation='Prompt engineering focuses on designing inputs that maximize the quality, relevance, and accuracy of AI model outputs by optimizing phrasing, structure, and context.',
            order=1
        )
        Option.objects.create(question=q1, text='To write code faster', is_correct=False, order=1)
        Option.objects.create(question=q1, text='To design inputs that maximize the quality of AI outputs', is_correct=True, order=2)
        Option.objects.create(question=q1, text='To debug hardware issues', is_correct=False, order=3)
        Option.objects.create(question=q1, text='To create user interfaces', is_correct=False, order=4)

        q2 = Question.objects.create(
            quiz=quiz2,
            text='Which technique helps improve prompt clarity and specificity?',
            explanation='Providing detailed context and specific examples in your prompts helps the model understand exactly what you want, leading to more accurate and relevant responses.',
            order=2
        )
        Option.objects.create(question=q2, text='Using vague language', is_correct=False, order=1)
        Option.objects.create(question=q2, text='Providing detailed context and examples', is_correct=True, order=2)
        Option.objects.create(question=q2, text='Writing very short prompts', is_correct=False, order=3)
        Option.objects.create(question=q2, text='Using random capitalization', is_correct=False, order=4)

        q3 = Question.objects.create(
            quiz=quiz2,
            text='What is "few-shot prompting"?',
            explanation='Few-shot prompting involves providing a few examples of the desired input-output pattern within the prompt, helping the model learn the task format and expectations.',
            order=3
        )
        Option.objects.create(question=q3, text='Taking photos with AI', is_correct=False, order=1)
        Option.objects.create(question=q3, text='Providing multiple examples to guide the model', is_correct=True, order=2)
        Option.objects.create(question=q3, text='Using minimal tokens', is_correct=False, order=3)
        Option.objects.create(question=q3, text='Shooting basketball', is_correct=False, order=4)

        q4 = Question.objects.create(
            quiz=quiz2,
            text='Why is it important to iterate and refine prompts?',
            explanation='LLMs can produce varying outputs based on subtle prompt differences. Iterative refinement helps identify the most effective phrasing and structure for consistent, high-quality results.',
            order=4
        )
        Option.objects.create(question=q4, text='To waste time', is_correct=False, order=1)
        Option.objects.create(question=q4, text='Because LLMs may respond differently to subtle changes', is_correct=True, order=2)
        Option.objects.create(question=q4, text='It is not important', is_correct=False, order=3)
        Option.objects.create(question=q4, text='To increase costs', is_correct=False, order=4)

        q5 = Question.objects.create(
            quiz=quiz2,
            text='What is the purpose of system prompts in LLM applications?',
            explanation='System prompts set the behavioral context for the AI, defining its role, tone, constraints, and guidelines for all subsequent interactions within a session.',
            order=5
        )
        Option.objects.create(question=q5, text='To install system software', is_correct=False, order=1)
        Option.objects.create(question=q5, text='To define the AI\'s role and behavior guidelines', is_correct=True, order=2)
        Option.objects.create(question=q5, text='To format hard drives', is_correct=False, order=3)
        Option.objects.create(question=q5, text='To debug network issues', is_correct=False, order=4)

        q6 = Question.objects.create(
            quiz=quiz2,
            text='What is "chain-of-thought" prompting?',
            explanation='Chain-of-thought prompting encourages the model to show its reasoning process step-by-step, leading to more accurate and explainable answers, especially for complex problems.',
            order=6
        )
        Option.objects.create(question=q6, text='Linking multiple API calls', is_correct=False, order=1)
        Option.objects.create(question=q6, text='Encouraging the model to explain its reasoning step-by-step', is_correct=True, order=2)
        Option.objects.create(question=q6, text='Creating blockchain networks', is_correct=False, order=3)
        Option.objects.create(question=q6, text='Physical exercise routine', is_correct=False, order=4)

        q7 = Question.objects.create(
            quiz=quiz2,
            text='Which strategy can help prevent prompt injection attacks?',
            explanation='Input validation and sanitization help prevent malicious users from injecting instructions that could override your intended prompt behavior or access unauthorized functionality.',
            order=7
        )
        Option.objects.create(question=q7, text='Accepting all user inputs without validation', is_correct=False, order=1)
        Option.objects.create(question=q7, text='Validating and sanitizing user inputs', is_correct=True, order=2)
        Option.objects.create(question=q7, text='Using longer prompts', is_correct=False, order=3)
        Option.objects.create(question=q7, text='Ignoring security concerns', is_correct=False, order=4)

        self.stdout.write(self.style.SUCCESS(f'Created quiz: {quiz2.title} with {quiz2.questions.count()} questions'))

        # Quiz 3: Workflow Automation
        quiz3 = Quiz.objects.create(
            title='Workflow Automation with AI',
            description='Learn how to design and implement automated workflows using AI agents, including orchestration, error handling, and integration patterns.'
        )

        q1 = Question.objects.create(
            quiz=quiz3,
            text='What is the main benefit of AI-powered workflow automation?',
            explanation='AI automation reduces manual effort while improving accuracy and consistency by handling repetitive tasks, making intelligent decisions, and adapting to variations in data.',
            order=1
        )
        Option.objects.create(question=q1, text='Increased manual work', is_correct=False, order=1)
        Option.objects.create(question=q1, text='Reduced manual effort and increased accuracy', is_correct=True, order=2)
        Option.objects.create(question=q1, text='Higher error rates', is_correct=False, order=3)
        Option.objects.create(question=q1, text='More complex processes', is_correct=False, order=4)

        q2 = Question.objects.create(
            quiz=quiz3,
            text='What is a workflow orchestrator?',
            explanation='A workflow orchestrator coordinates multiple tasks and agents, managing dependencies, data flow, and execution order to ensure complex processes complete successfully.',
            order=2
        )
        Option.objects.create(question=q2, text='A music conductor', is_correct=False, order=1)
        Option.objects.create(question=q2, text='A system that coordinates task execution and dependencies', is_correct=True, order=2)
        Option.objects.create(question=q2, text='A type of database', is_correct=False, order=3)
        Option.objects.create(question=q2, text='A testing framework', is_correct=False, order=4)

        q3 = Question.objects.create(
            quiz=quiz3,
            text='Why is error handling important in automated workflows?',
            explanation='Proper error handling ensures workflows can recover from failures gracefully, maintain data integrity, and provide visibility into issues for human intervention when needed.',
            order=3
        )
        Option.objects.create(question=q3, text='It is not important', is_correct=False, order=1)
        Option.objects.create(question=q3, text='To ensure graceful recovery and maintain reliability', is_correct=True, order=2)
        Option.objects.create(question=q3, text='To slow down execution', is_correct=False, order=3)
        Option.objects.create(question=q3, text='To create more bugs', is_correct=False, order=4)

        q4 = Question.objects.create(
            quiz=quiz3,
            text='What is the purpose of idempotency in workflow design?',
            explanation='Idempotency ensures that repeating an operation produces the same result, which is crucial for retry logic and preventing duplicate or inconsistent actions in automated systems.',
            order=4
        )
        Option.objects.create(question=q4, text='To make operations slower', is_correct=False, order=1)
        Option.objects.create(question=q4, text='To ensure operations can be safely retried without side effects', is_correct=True, order=2)
        Option.objects.create(question=q4, text='To increase complexity', is_correct=False, order=3)
        Option.objects.create(question=q4, text='To consume more resources', is_correct=False, order=4)

        q5 = Question.objects.create(
            quiz=quiz3,
            text='Which pattern is useful for handling long-running AI tasks?',
            explanation='Asynchronous processing with callbacks or polling allows applications to remain responsive while AI tasks execute, and provides mechanisms to check status and retrieve results when complete.',
            order=5
        )
        Option.objects.create(question=q5, text='Blocking synchronous calls', is_correct=False, order=1)
        Option.objects.create(question=q5, text='Asynchronous processing with callbacks or polling', is_correct=True, order=2)
        Option.objects.create(question=q5, text='Ignoring the task', is_correct=False, order=3)
        Option.objects.create(question=q5, text='Manual intervention', is_correct=False, order=4)

        q6 = Question.objects.create(
            quiz=quiz3,
            text='What is a DAG (Directed Acyclic Graph) used for in workflows?',
            explanation='DAGs represent task dependencies and execution order, ensuring tasks run in the correct sequence while allowing parallel execution of independent tasks for optimal efficiency.',
            order=6
        )
        Option.objects.create(question=q6, text='To create circular dependencies', is_correct=False, order=1)
        Option.objects.create(question=q6, text='To represent task dependencies and execution order', is_correct=True, order=2)
        Option.objects.create(question=q6, text='To slow down processing', is_correct=False, order=3)
        Option.objects.create(question=q6, text='To store data', is_correct=False, order=4)

        self.stdout.write(self.style.SUCCESS(f'Created quiz: {quiz3.title} with {quiz3.questions.count()} questions'))

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully seeded {Quiz.objects.count()} quizzes!'))
        self.stdout.write(f'Total questions: {Question.objects.count()}')
        self.stdout.write(f'Total options: {Option.objects.count()}')
