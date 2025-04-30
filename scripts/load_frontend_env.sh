export VUE_APP_NAME="ケミカン"
 
export VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY=$(gcloud secrets versions access latest --secret="VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY")
  
export VUE_APP_SERVICE_HELP_DOCUMENT="https://support.chemican.com/hc/ja"
 
export VUE_APP_CONTACT_PAGE="https://chemican.com/ja/contact"

export VUE_APP_CONTACT_PAGE_EN="https://chemican.com/en/contact"

export VUE_APP_CHEMICAN_URL="https://chemican.com"

export ALLOWEDIP=$(gcloud secrets versions access latest --secret="ALLOWEDIP")
