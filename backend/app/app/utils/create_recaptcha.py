import os
import logging
from google.cloud import recaptchaenterprise_v1
from google.api_core.exceptions import GoogleAPIError
# from google.cloud.recaptchaenterprise_v1.types import Assessment

# Set up logging
logger = logging.getLogger(__name__)


def create_recaptcha_assessment(token: str, recaptcha_action: str) -> recaptchaenterprise_v1.Assessment:
    """Create a reCAPTCHA assessment to analyze the risk of a UI action.

    Args:
        token (str): The token from the reCAPTCHA client-side integration.
        recaptcha_action (str): The action name for the reCAPTCHA.

    Returns:
        Assessment: The reCAPTCHA assessment response object, or None if invalid.
    """
    # Define constants for project ID and reCAPTCHA key
    PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
    RECAPTCHA_KEY = os.getenv("RECAPTCHA_SECRET_KEY")

    client = recaptchaenterprise_v1.RecaptchaEnterpriseServiceClient()
    event = recaptchaenterprise_v1.Event(site_key=RECAPTCHA_KEY, token=token)
    assessment = recaptchaenterprise_v1.Assessment(event=event)
    project_name = f"projects/{PROJECT_ID}"
    request = recaptchaenterprise_v1.CreateAssessmentRequest(
        parent=project_name, assessment=assessment
    )
    try:
        response = client.create_assessment(request=request)

        # Check if the token is valid
        if not response.token_properties.valid:
            print(
                f"Invalid reCAPTCHA token: {response.token_properties.invalid_reason}")
            return None

        # Ensure the action matches the expected action
        if response.token_properties.action != recaptcha_action:
            print(
                f"Action mismatch: expected {recaptcha_action}, got {response.token_properties.action}")
            return None

    except GoogleAPIError as e:
        print(f"Error occurred: {e}")

    return response
