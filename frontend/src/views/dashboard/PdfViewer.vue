<template>
  <div ref="pdfview" class="height-without-header">
    <v-progress-linear
      v-if="loading"
      indeterminate
      color="green"
    ></v-progress-linear>
  </div>
</template>

<script setup lang="ts">
import WebViewer from '@pdftron/pdfjs-express-viewer';
import { onMounted, ref, watch } from 'vue';
import { usePermissionComposable } from '@/composables/usePermission';
import store from '@/store';
import { readUserLocale } from '@/store/main/getters';
// https://pdfjs.express/
const props = defineProps({
  pdf: {
    type: String,
    default: '',
  },
  fileName: {
    type: String,
    default: 'document.pdf',
  },
});
const pdfview = ref('');
let instance: WebViewer | null = null;
const loading = ref(true);

const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

const mapLocaleToViewerLanguage = (locale: string): string => {
  // Map application locales to PDFjs Express supported language codes
  switch (locale) {
    case 'ja-JP':
      return 'ja';
    case 'en-US':
    default:
      return 'en';
  }
};

const updateViewerLanguage = () => {
  if (!instance || !instance.UI || !instance.UI.setLanguage) return;

  const locale = readUserLocale(store);
  const language = mapLocaleToViewerLanguage(locale);

  // Set language in PDFjs Express Viewer
  instance.UI.setLanguage(language);
};

const base64ToBlob = (base64: string): Blob | null => {
  const bin = atob(base64.replace(/^.*,/, ''));
  const buffer = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) {
    buffer[i] = bin.charCodeAt(i);
  }
  try {
    const blob = new Blob([buffer.buffer], {
      type: 'application/pdf',
    });
    return blob;
  } catch (e) {
    return false;
  }
};

const pdfjsExpressViewerApiKey =
  process.env.VUE_APP_PDFJS_EXPRESS_VIEWER_API_KEY;

const initPdfjsExpressInstance = async () => {
  const locale = readUserLocale(store);
  const language = mapLocaleToViewerLanguage(locale);

  instance = await WebViewer(
    {
      path: './pdfjsexpress',
      licenseKey: pdfjsExpressViewerApiKey,
    },
    pdfview.value
  );
  // NOTES: Hide header items
  // @see https://pdfjs.express/documentation/ui-customization/customizing-header

  // NOTES: Hide settings menu items
  // @see https://pdfjs.express/api/7.0/WebViewerInstance.MenuOverlay.html
  if (!hasPermission(P.SDS_DOWNLOAD)) {
    const menuItems = instance.settingsMenuOverlay.getItems();
    instance.settingsMenuOverlay.update(
      menuItems.filter((item) => {
        return !['downloadButton', 'printButton'].includes(item.dataElement);
      })
    );
  }
  instance.UI.setLanguage(language);
};

const renderPdf = async () => {
  if (!instance) {
    throw new Error('instance is not initialized');
  }
  loading.value = true;
  const doc = base64ToBlob(props.pdf);
  const url = URL.createObjectURL(doc);
  await instance.UI.loadDocument(url, {
    filename: props.fileName,
  });
  instance.setFitMode(instance.FitMode.FitWidth);
  loading.value = false;
};

onMounted(async () => {
  pdfview.value;
  await initPdfjsExpressInstance();
  await renderPdf();

  // Watch for language changes
  store.watch(
    () => readUserLocale(store),
    () => {
      updateViewerLanguage();
    }
  );
});

watch(
  () => [props.pdf, props.fileName],
  async () => {
    await renderPdf();
  }
);
</script>
