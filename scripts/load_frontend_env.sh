export VUE_APP_NAME="ケミカン"
 
export VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY=$(gcloud secrets versions access latest --secret="VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY")
  
export VUE_APP_SERVICE_HELP_DOCUMENT="https://file.sdsocr.com/how_to_use_chemican.pdf"
 
export VUE_APP_CONTACT_PAGE=https://goodmoneyger.zendesk.com/hc/ja/requests/new

export ALLOWEDIP=$(gcloud secrets versions access latest --secret="ALLOWEDIP")
