from celery import shared_task
from django.utils import timezone
import logging
import random

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def send_quiz_completion_email(self, attempt_id):
    """
    Asynchronous task to send quiz completion email notification.
    This is a mock implementation that simulates email sending.
    """
    from .models import Attempt, EmailNotification

    try:
        # Get the attempt
        attempt = Attempt.objects.get(id=attempt_id)

        # Get or create email notification record
        notification, created = EmailNotification.objects.get_or_create(
            attempt=attempt,
            defaults={'status': 'pending'}
        )

        logger.info(f"Processing email notification for attempt {attempt_id}")

        # Mock email service - simulate 90% success rate
        # In production, this would call an actual email service
        success = random.random() < 0.9

        if not success:
            # Simulate email service failure
            error_msg = "Mock email service temporarily unavailable"
            notification.status = 'failed'
            notification.error_message = error_msg
            notification.retry_count += 1
            notification.save()

            logger.warning(f"Email send failed for attempt {attempt_id}: {error_msg}")

            # Retry the task if we haven't exceeded max retries
            if notification.retry_count < 3:
                raise self.retry(exc=Exception(error_msg))

            return {
                'status': 'failed',
                'attempt_id': attempt_id,
                'error': error_msg
            }

        # Mock successful email sending
        email_content = {
            'to': attempt.user.email,
            'subject': f'Quiz Results: {attempt.quiz.title}',
            'body': f"""
            Hello {attempt.user.name},

            You have completed the quiz: {attempt.quiz.title}

            Your Results:
            - Score: {attempt.score}/{attempt.total_questions}
            - Percentage: {attempt.percentage}%
            - Feedback: {attempt.get_feedback()}
            - Completion Time: {attempt.completed_at}

            Thank you for taking the quiz!
            """
        }

        # Log the mock email content
        logger.info(f"Mock email sent to {attempt.user.email}: {email_content}")

        # Update notification status
        notification.status = 'sent'
        notification.sent_at = timezone.now()
        notification.save()

        return {
            'status': 'sent',
            'attempt_id': attempt_id,
            'email': attempt.user.email,
            'timestamp': notification.sent_at.isoformat()
        }

    except Attempt.DoesNotExist:
        logger.error(f"Attempt {attempt_id} not found")
        return {
            'status': 'failed',
            'attempt_id': attempt_id,
            'error': 'Attempt not found'
        }

    except Exception as e:
        logger.error(f"Error sending email for attempt {attempt_id}: {str(e)}")

        # Update notification with error
        try:
            notification.status = 'failed'
            notification.error_message = str(e)
            notification.retry_count += 1
            notification.save()
        except:
            pass

        # Retry the task
        raise self.retry(exc=e)
