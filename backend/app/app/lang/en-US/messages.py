locale = {
  'test': 'hello world {}',
  'login_expired': "Your login has expired. Please login again.",
  'invalid_token': "Invalid token. Please login again.",
  'user_not_found': "User not found.",
  'inactive_user': "Inactive user.",
  'not_company_user': "Not Company User.",
  'not_user': "Not User.",
  'not_allowed_ip': "Not Allowed IP.",
  'unauthorized_role': "Not Authorized Role.",
  'upload_limit_exceeded': "Upload limit exceeded.",
  'bad_request': "Bad Request.",
  'encode_type_invalid': 'The character encoding in the field is invalid.',
  'wrong_department': "Other departments' data cannot be downloaded.",
  'tag_name_invalid': "Tag name is not valid.",
  'department_name_invalid':"Department name is not valid.",
  'sds_department_non_edit': "You cannot edit SDS for departments to which you do not belong.",
  'sds_id_is_not_null': "SDS Id can't be null",
  'sds_id_is_not_exist': "Can't be non-existing ID",
  'sds_name_is_not_null': "SDS Name can't be null",
  'sds_file_is_not_pdf': "The extension is not .pdf",
  'sds_tag_name_is_not_over_45': "Tag: Please enter 45 characters or less.",
  'sds_risk_assess_date_type': "The Risk assess date needs to be in 'YYYY-MM-DD' format.",
  'sds_supplier_confirmation_date_type': "The Supplier confirmation date needs to be in 'YYYY-MM-DD' format.",
  'sds_department_charator_issue': "Department name is invalid. Please use Japanese, alphabet, numbers, etc. for the department name (special characters, etc. cannot be used at the beginning of a sentence",
  'sds_department_edit_permison': "Non-administrators cannot edit SDS from other departments.",
  'sds_department_non_exist': "The department you entered does not exist.",
  'send_csv_download_email_subject':"[Chemican] Bulk editing of SDS using CSV files has been completed.",
  'send_csv_download_email_body': """
**Dear {}** <br/>
Thank you for your support. This is Chemican.<br/>
We have completed the bulk editing of SDS using CSV files.<br/>
Number of SDS successfully edited: {} items <br/>
Number of SDS unsuccessfully edited: {} items <br/>
You can check the results from the SDS list.<br/>
* This email is sent to customers who use Chemican.<br/>
As this is a send-only address, we will not be able to reply to your reply.<br/>
We appreciate your understanding.<br/>
If you have any questions, please contact the following inquiry desk.<br/>
====================================== <br/>
Chemican Co., Ltd. <br/>
〒104-0045 <br/>
3-7-1 Tsukiji, Chuo-ku, Tokyo <br/>
Company website: https://chemican.net/ <br/>
Chemican website: https://sdsocr.com/ <br/>
Contact us: <br/>
https://chemican.com/ja/contact <br/>
====================================
  """,
  'username_already_exists': "The user with this username already exists in the system.",
  'phone_already_used': "This phone number is already tied to another account. Please use a different number or log in to your existing account.",
  'user_invitation_message': "[Chemican] {} has invited you to Chemican.",
  'hubspot_api_failure_user_invitation': "Failed to call HubSpot API. \nProcessing: user invitation. \nCompany name: {}. \nCompany ID: {}. \nUser ID: {}.",
  'new_user_added_info': "New user has been added. Company Name: {}. Name: {}. Email: {}. Department Name: {}. Position: {}. Phone number: {}. Authority: {}. Hubspot URL: {}.",
  'user_deleted_info': "User deleted. Company Name: {}. Name: {}. Email: {}.",
  'hubspot_api_failure_csv_registration': "Call to HubSpot API failed. \nProcessing: CSV user batch registration. \nCompany name: {}. \nCompany ID: {}. \nUser Email: {}.",
  'csv_registration_complete': "CSV batch registration of users has been done. Company name: {}. Company ID: {}.",
  'csv_registration_failure': "Creating User By CSV failed.\nCompany name: {}\nCompany ID: {}\nUser Email: {}\nInitial Password: {}\nActivation Link: {}",
  'upload_csv_file': "Please upload CSV file.",
  'duplicate_email_in_csv': "The same email address exists in the CSV file. {}",
  'already_registered_user': "{} line: already registered user.",
  'user_to_update_not_found': "{} line: The user to be updated does not exist.",
  'invalid_role': "{} line: invalid role.",
  'invalid_role_name': "{} line: contains a nonexistent permission name.",
  'invalid_department_name': "{} line: contains a nonexistent department name.",
  'unchanged_user_skipped': "{} line: skipped because the user information to be updated has not changed.",
  'description': "Description",
  'email_address': "Email Address.",
  'export_type': "Export Type",
  'family_name': "Family Name.",
  'first_name': "First Name.",
  'frequency': "Frequency",
  'middle_name': "Middle Name.",
  'name': "Name",
  'position': "Post/Position.",
  'phone_number': "Phone Number.",
  'role': "Authorization.",
  'is_subscribe': "Analysis Email Delivery Subscription.",
  'not_set_value': "{} is not set.",
  'over_length': "{} is greater than {} characters.",
  'over_cc_users': "Recipient to be Added in CC is greater than {}.",
  'over_max_create_export_settings': "The maximum number of scheduled export settings has been exceeded.",
  'invalid_parameter': "{} is invalid.",
  'invalid_properties': "{} line: {} is invalid.",
  'error_message': "{} line: {}.",
  'error_invalid_subcribe_status': "Please enter「配信する」 or 「配信しない」",
  'csv_upload_summary': "In Total {}. \nNew: {}. \nUpdate: {}. \nSkip {} for unchanged.",
  'csv_upload_result': "{} performed user CSV upload. {}.",
  'pdf_download_plan_limit': "This function is only available to customers with a paid plan. If you would like to use this function, please contact us by clicking 'Contact Us' in the upper right corner of the Kemikan menu bar. ",
  'pdf_download_count_limit': "You have exceeded your monthly download limit",
  'pdf_download_file_limit': "You have exceeded the maximum number of SDS files that can be downloaded at one time, which is 3,000",
  'pdf_download_subject': "You have completed the bulk download of SDS data",
  'send_pdf_download_email':"""
      Mx.{}<br>
      <br>
      Thank you for your support. This is Chemican.<br>
      Bulk download of SDS has been completed.<br>
      Click the link below to complete the download.<br>
      ▼ Download link <a href='{}'>this link</a> to download. <br>
      ※ The link expires in 72 hours. Please download as soon as possible. <br>
      ※ This email is sent to customers who use Chemican.<br>
      <br>
      This is a send-only address, so we will not be able to reply to your reply.<br>
      Thank you for your understanding.<br>
      If you have any questions, please contact the following inquiry desk.<br>
      ===================================================<br>
      Chemican Co., Ltd.<br>
      〒104-0045<br>
      3-7-1 Tsukiji, Chuo-ku, Tokyo<br>
      <br>
      Company website: https://chemican.net/<br>
      Chemican website: https://sdsocr.com/<br>
      Inquiries: https://chemican.com/ja/contact<br>
      ==================================================<br>
    """,
  'registration_email': """
Dear {last_name}<br/>
<br/>
Thank you for your attention. This is Chemican System Operator.<br/>
Chemican is a service that allows you to upload your SDS and AI-OCR will automatically scan and convert it into data.<br/>
<br/>
Please click <a href='{origin_url}/#/signup/activation?token={token}'>this link</a> to complete your registration.<br/>
<br/>
Initial password: {password}<br/>
<br/>
The URL is valid for 24 hours.<br/>
If you can't click the above link, please access the following URL to complete your registration.<br/>
{origin_url}/#/signup/activation?token={token}<br/>
<br/>
If the above activation link has expired, please contact your company's Chemican administrator and request them to resend the activation link.<br/>
<br/>
Help page: <a href='{support_url}'>Login Error Messages / Solutions</a> may also be helpful.<br/>
<br/>
-----<br/>
SDS data conversion is a simple 2-step process.<br/>
1. Login to {origin_url}/#/login<br/>
2. Upload the SDSs you want to convert to data (Free plan has a limit of 10 SDSs)<br/>
<br/>
For more information on how to use Chemican, please refer to the following link.<br/>
https://chemican.com/contact<br/>
<br/>
Please note that Chemican's professional staffs make final checks on the data scanned by AI.<br/>
Therefore, please note that in some cases, it may take 5-7 business days to complete data conversion.<br/>
<br/>
We can also provide you with more information about Chemican online.<br/>
Please use the scheduling tool below to select one date and time that is convenient for you.<br/>
<br/>
https://b-book.run/@chemican_aeall<br/>
<br/>
Thank you for your cooperation.<br/>
<br/>
※This e-mail is sent to all Chemican users.<br/>
We will not be able to reply to your inquiry as this is a send-only address.<br/>
<br/>
If you have any questions, please contact us at the following inquiry desk.<br/>
<br/>
===================================<br/>
Chemican Corporation<br/>
Postal Code 104-0045<br/>
3-7-1 Tsukiji, Chuo-ku, Tokyo<br/>
<br/>
Company Website: https://chemican.com/corporate<br/>
Chemican Website: https://chemican.com<br/>
Inquiries: https://chemican.com/contact<br/>
===================================<br/>
  """,
  'duplicate_department': "A department with the same name already exists.",
  'department_delete_error': "Cannot delete because there is a user or SDS associated with the department.",
  'already_registered_ip': "This IP address is already registered.",
  'first_ip_mismatch': "The first IP address to be registered should be the same as the current IP address.",
  'hubspot_sds_upload_failure': "Call to HubSpot API failed\nProcessing: SDS upload\nCompany name: {}\nCompany ID: {}\nSDS IDs: {}",
  'sds_upload_success': "SDS has been uploaded\nCompany name: {}\nPlan: {}\nCounts uploaded: {}\nName: {}\nHubspot URL: {}",
  'data_analysis_deletion_error': "Data under analysis cannot be deleted",
  'uploaded_sds': "\nUploaded SDS:",
  'success_message': "success",
  'processing_error': "An error occurred during processing. Please wait a moment and try again.",
  'incomplete_analysis_export_error': "Data for which analysis has not been completed cannot be exported.",
  'analysis_complete_not_included_error': "Analysis complete not included.",
  'invalid_file_format': "Invalid file format.",
  'character_code_required_csv': "Character code is required for normal csv export type.",
  'character_code_required_simple_export': "Character code is required for simple export type.",
  'invalid_export_type': "Invalid export type.",
  'long_tag_name_error': "Tag name is too long. Maximum length is 45 characters.",
  'existing_tag_error': "The tag with this tag name already exists in the system.",
  'internal_server_error': "Internal Server Error.",
  'nonexistent_tag_error': "This tag doesn't exist in the database.",
  'not_authenticated_error': "Not Authenticated.",
  'checklist_creation_requested': "Checklist creation has been requested\nCompany name: {}\nName: {}\nEmail: {}\nDepartment name: {}\nPosition: {}\nPhone number: {}\nHubspot URL: {}\nList name: {}\nDetails: {}\nLaws/Bylaws: {}",
  'recaptcha_failed_error': "Invalid or failed reCAPTCHA. Please try again.",
  'hubspot_api_call_failed': "HubSpot API call failed\nProcessing: Request for material(JA)\nCompany name: {}\nPerson who inquired:{} {}",
  'services_materials_inquiry': "You have inquired about our services materials\nCompany Name: {}\nName: {}\nEmail: {}\nDepartment: {}\nPosition: {}\nPhone number: {}\nHubspot URL: {}",
  'chemican_materials_overview': "[Chemican] Sending overview materials",
  'product_code_already_exists': "Product code already exists.",
  'chemican_overview_materials_email': """
  Dear {},<br>
  <br>
  Thank you for your interest. <br>
  This is Chemican.<br>
  <br>
  Thank you very much for downloading the overview materials of Chemican SDS Management.<br>
  <br>
  Please download the materials from the following link:<br>
  {}<br>
  <br>
  In addition, Chemican SDS Management offers a free trial.<br>
  By signing up through the link below, you can try converting 10 SDSs into data for free.<br>
  <br>
  ▼ Try the free trial ▼<br>
  <a href="{}/en/signup" target="_blank">{}/en/signup</a><br>
  <br>
  -----<br>
  <br>
  For more detailed instructions on how to use Chemican SDS Management, please refer to the link below:<br>
  <a href="https://support.chemican.com/hc/ja" target="_blank">https://support.chemican.com/hc/ja</a><br>
  <br>
  Please note that the data scanned by AI will be finally reviewed by our professional staff.<br>
  Therefore, it may take about 5 to 7 business days to complete the data conversion.<br>
  <br>
  We are also available to explain more about Chemican online.<br>
  Please choose a convenient date and time using the scheduling tool below:<br>
  <a href="https://b-book.run/@chemican_aeall" target="_blank">https://b-book.run/@chemican_aeall</a><br>
  <br>
  Thank you for your cooperation.<br>
  <br>
  ※ This email is sent to Chemican users.<br>
  Please note that replies cannot be answered as this is a send-only address.<br>
  <br>
  If you have any questions, please contact us at the inquiry desk below.<br>
  <br>
 
  ===================================<br>
 
  Chemican Corporation<br>
 
  Postal Code 104-0045<br>
 
  3-7-1 Tsukiji, Chuo-ku, Tokyo<br>
 
  <br>
 
  Company Website: https://chemican.com/corporate<br>
 
  Chemican Website: https://chemican.com<br>
 
  Inquiries: https://chemican.com/contact<br>
 
  ===================================<br>
 
  """,
  'chemican_inquiry_response': "Inquiry Regarding Chemican",
  'chemican_inquiry_followup_email' : """

 Dear {}.<br>
 
 <br>
 
 I trust this message finds you well. <br>We recently received an inquiry through our website regarding Chemican, an AI-OCR for Safety Data Sheets. <br>I'm reaching out personally to address any queries and offer additional information.
 
 <br>
 
 <br>
 
 We take great pride in our ability to ensure precise data extraction and our advantage in identifying potential regulatory violations.<br>
 
 I would be thrilled to delve deeper into the capabilities of Chemican and provide answers to any questions you may have.<br>
 
 To facilitate this, we can schedule a brief (15-minute) online meeting at a time that suits you. <br>Please select a suitable date and time from my Calendly.<br>
 
 https://calendly.com/chemican_schedule/60min<br>
 
 <br>
 
 We eagerly anticipate the opportunity to assist you and deliver customized solutions that align with your requirements.<br>
 
 Best regards,
 
 <br>
 
 <br>
 
 ---<br>
 
 Tosh Shimizu<br>
 
 CEO<br>
 
 Chemican Inc.<br>
 
 t-shimizu@chemican.com<br>
 
  """,
  'login_failed_invalid_credentials': "Login failed. Please check your email address or password again.",
  'login_failed_incomplete_registration': "You cannot log in because your account registration is not yet completed. Please open the email “[Chemican] Please complete your account registration” and complete your account registration.",
  'login_failed_user_not_found': "The user with this username does not exist in the system.",
  'password_reset_request': "[Chemican] Password Reset - Dear {}",
  'password_reset_email': """
Dear {},<br>
<br>
Thank you for your continued support. This is Chemican.<br>
<br>
Please change your password via <a href='{}/#/reset-password?token={}'>this link</a>.<br>
<br>
URL is expired within 24 hours<br>
<br>
<br>
-----<br>
SDS data conversion is simple with just two steps:<br>
1. Log in at {}/#/login<br>
2. Upload the SDS you want to convert (free plan has a limit of 10 uploads)<br>
<br>
For detailed instructions on how to use Chemican, please refer to the following link:<br>
https://chemican.com/contact<br>
<br>
Please note that Chemican scans the data with AI, but our expert staff performs a final verification.<br>
Therefore, it may take 5-7 business days to complete the data conversion. We appreciate your understanding.<br>
<br>
We can also provide a detailed explanation of Chemican online.<br>
Please select a convenient time from the scheduling tool below:<br>
<br>
https://b-book.run/@chemican_aeall<br>
<br>
Thank you very much.<br>
<br>
This email was sent to customers using Chemican.<br>
As this is a no-reply address, we are unable to respond to any replies.<br>
<br>
If you have any questions, please contact us at the support link below:<br>
<br>
===================================<br>
Chemican Inc.<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo 104-0045<br>
<br>
Company website: https://chemican.com/corporate<br>
Chemican website: https://chemican.com<br>
Support contact: https://chemican.com/contact<br>
===================================<br>
  """,
  'password_update_success': "Password updated successfully",
  'account_registration_incomplete': "[Chemican]Complete Your Chemican Registration - Dear {}",
  'account_registration_activation_email': """
Dear {last_name}<br>

<br>
Thank you for registering with Chemican.<br>

To complete your Chemican registration, please click <a href='{origin_url}/#/signup/activation?token={token}'>here</a>.<br>

<br>
Your initial password is: {password}<br>

<br>
Please note that the activation link is valid for 24 hours.<br>

If the link above does not work, you can also copy and paste the following URL into your browser:<br>
{origin_url}/#/signup/activation?token={token}<br>
<br>
<br>
For any questions or technical support, please reach out to us through our contact form:
https://chemican.com/contact
<br>
Warm regards,<br>
The Chemican Team
<br>
This is an automated message. Please do not reply to this email.
<br>
===================================<br>
Chemican Inc.<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo 104-0045, Japan<br>
Website: https://chemican.com<br>
===================================<br>

  """,
  'token_mismatch_error': "Token mismatch.",
  'emails_sent_count': "{} emails have been sent",
  'account_deleted_notification': "[Chemican]Account deleted - Dear {}",
  'account_deleted_email': """
Dear {},<br>

<br>
Thank you for registering with Chemican.<br>

As the registration was not completed within {} days, we have deleted your account.<br>

<br>
If you would like to use Chemican again, please register via the following URL if you registered on your own:<br>

{}/#/signup<br>

If you were invited to register, please request the inviter to send you a new invitation.<br>

<br>
※ This email was sent to customers using Chemican.<br>
As this is a no-reply address, we are unable to respond to any replies.<br>

<br>
If you have any questions, please contact us through the support link below:<br>

<br>
===================================<br>

Chemican Inc.<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo 104-0045<br>

<br>
Company website: https://chemican.com/corporate<br>
Chemican website: https://chemican.com<br>
Support contact: https://chemican.com/contact<br>

===================================<br>

  """,
  'users_deleted_count': "{} users have been deleted",
  'incorrect_request': "Incorrect request",
  'company_mismatch_error': "Company does not match",
  'status_not_available_for_request': "Status is not available for request.",
  'account_registration_reminder': '[Chemican]Complete Your Chemican Account Setup - Dear {}',
  'account_registration_reminder_email': """
Dear {last_name},<br>
<br>
Thank you for choosing Chemican.
<br>
Chemican is a platform that allows you to easily convert Safety Data Sheets (SDS) into structured digital data.<br>
Simply upload your files — our AI-powered OCR will scan them automatically.<br>
After that, our team of specialists will verify the results to ensure accuracy and reliability.<br>
<br>
<br>

To activate your Chemican account, please click <a href='{origin_url}/#/signup/activation?token={token}'>here</a>.<br>
<br>
Your initial password is: {password}<br>
<br>
Please note that the activation link is valid for 24 hours..<br>
If the link above does not work, you can also activate your account by copying and pasting the following URL into your browser:<br>
{origin_url}/#/signup/activation?token={token}<br>
<br>
If your activation link has expired, please contact the Chemican administrator within your organization to request a new link.
<br>
Help page: <a href='{support_url}'>Login Error Messages / Solutions</a> may also be helpful.<br>
<br>
Getting Started Is Easy<br>
1. Log in at https://sdsocr.com/#/login<br>
2. Upload the SDS files you'd like to convert<br>
   Note: The free plan supports up to 10 files.<br>
<br>
Please note that while the initial scan is performed by AI, all data is manually reviewed by our professional team before finalization.<br>
Because of this, processing may take 5 to 7 business days, depending on the volume of files.<br>
<br>
To learn more about Chemican, feel free to book a meeting using the link below:
https://b-book.run/@chemican_aeall<br>
<br>
For any questions or technical support, please reach out to us through our contact form:<br>
https://chemican.com/contact<br>
<br>
Thank you once again for choosing Chemican.<br>
We look forward to helping you make the most of your SDS data.<br>
<br>
Warm regards,<br>
The Chemican Team<br>
<br>
This is an automated message. Please do not reply to this email.<br>
<br>
===================================<br>
Chemican Inc.<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo 104-0045, Japan<br>
Website: https://chemican.com<br>
===================================<br>
  """,
  'incorrect_token': "Incorrect token",
  'token_expired_retry_registration': "Your token has already expired. Please send the account registration completion e-mail again.",
  'account_registration_completed': "[Chemican]Your registration is completed - Dear {}",
  'account_registration_completed_email': """
Dear {},<br>

<br>
Thank you for registering with Chemican.<br>

Your registration has been successfully completed.<br>

You can convert up to 10 SDS for free.<br>

Please log in and start scanning your SDS.<br>

<br>
——<br>

The login page is here:<br>

{}/#/login<br>

<br>
Your login email address is:<br>

{}<br>

<br>
Your login password is the password you set or the one included in the invitation email.<br>

——<br>

<br> <br> <br> <br> <br>
SDS data conversion is simple with just two steps:<br>

Log in at {}/#/login<br>
Upload the SDS you want to convert (free plan has a limit of 10 uploads)<br>
<br>
For detailed instructions on how to use Chemican, please refer to the following link:<br>

https://chemican.com/contact<br>

<br>
Please note that Chemican scans the data with AI, but our expert staff performs a final verification. Therefore, it may take 5-7 business days to complete the data conversion. We appreciate your understanding.<br>

<br>
We can also provide a detailed explanation of Chemican online. Please select a convenient time from the scheduling tool below:<br>

https://b-book.run/@chemican_aeall<br>

<br>
Thank you very much.<br>

<br>
※ This email was sent to customers using Chemican.<br>
As this is a no-reply address, we are unable to respond to any replies.<br>

<br>
If you have any questions, please contact us through the support link below:<br>

<br>
===================================<br>

Chemican Inc.<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo 104-0045<br>

<br>
Company website: https://chemican.com/corporate<br>
Chemican website: https://chemican.com<br>
Support contact: https://chemican.com/contact<br>

===================================<br>
  """,
  'contact_inquiry_confirmation_email_attachment': "- Attachments: {} files received<br>",
  'contact_inquiry_confirmation_email_attachment_none': "- Attachments: None<br>",
  'contact_inquiry_confirmation_email_subject': "[Chemican] We have received your inquiry - Dear {}",
  'contact_inquiry_confirmation_email_body': """
Dear {} {}<br>
<br>
Thank you for contacting us.<br>
We have received your inquiry with the following information.<br>
<br>
- Name: {} {}<br>
- Company Name: {}<br>
- Email: {}<br>
- Phone: {}<br>
- Title: {}<br>
- Detail: {}<br>
{}
<br>
Thank you.<br>
<br>
※ This is a send-only address, so we will not be able to respond to your reply.<br>
<br>
If you have any questions, please contact our support desk below.<br>
<br>
===================================<br>
Chemican Inc.<br>
Zip Code: 104-0045<br>
3-7-1 Tsukiji, Chuo-ku, Tokyo<br>
<br>
Company Website： https://chemican.com/en/corporate<br>
Chemican Website： https://chemican.com/en<br>
Contact us： https://chemican.com/en/contact<br>
===================================<br>
""",
}
