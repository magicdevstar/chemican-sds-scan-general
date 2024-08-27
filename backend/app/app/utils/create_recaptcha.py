import os
import logging
from google.cloud import recaptchaenterprise_v1
from google.cloud.recaptchaenterprise_v1.types import Assessment

# Set up logging
logger = logging.getLogger(__name__)

# Environment variables for your Google Cloud Project and reCAPTCHA key
RECAPTCHA_KEY = os.getenv("RECAPTCHA_SECRET_KEY")
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT_ID")

def create_recaptcha_assessment(project_id: str, recaptcha_key: str, token: str, recaptcha_action: str) -> Assessment:
    """
    Creates a reCAPTCHA assessment to verify the user's reCAPTCHA token.
    
    Args:
        project_id (str): Google Cloud Project ID.
        recaptcha_key (str): reCAPTCHA site key.
        token (str): User's reCAPTCHA token.
        recaptcha_action (str): The action parameter set during reCAPTCHA integration on the client side.
    
    Returns:
        Assessment: A reCAPTCHA Enterprise assessment response.
    """
    try:
        # Initialize the reCAPTCHA Enterprise client
        client = recaptchaenterprise_v1.RecaptchaEnterpriseServiceClient()

        # Set up the event and assessment
        event = recaptchaenterprise_v1.Event(site_key=recaptcha_key, token=token)
        assessment = recaptchaenterprise_v1.Assessment(event=event)

        # Define the parent resource name
        project_name = f"projects/{project_id}"

        # Create the assessment request
        request = recaptchaenterprise_v1.CreateAssessmentRequest(
            parent=project_name,
            assessment=assessment
        )

        # Call the reCAPTCHA API to create an assessment
        response = client.create_assessment(request)

        # Check if the token is valid
        if not response.token_properties.valid:
            logger.error(
                "Invalid reCAPTCHA token. Reason: %s", response.token_properties.invalid_reason
            )
            return None

        # Check if the action matches
        if response.token_properties.action != recaptcha_action:
            logger.error("The action in the reCAPTCHA token does not match the expected action.")
            return None

        return response

    except Exception as e:
        logger.error("Failed to create reCAPTCHA assessment: %s", str(e))
        return None