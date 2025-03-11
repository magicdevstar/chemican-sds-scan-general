import { LanguageCode } from '@/interfaces/api/general/language';
import { generalApi } from '@/lib/api/general';
import { getLocalToken } from '@/utils';

export const getPreferredLocale = async (): Promise<LanguageCode> => {
  const token = getLocalToken();
  
  // Try to get saved preference from server first
  if (token) {
    try {
      const response = await generalApi.getUserLanguage(token);
      if (response?.data?.language_code) {
        return response.data.language_code;
      }
    } catch (error) {
      console.error('Failed to get language preference:', error);
    }
  }

  // No server preference, determine from browser
  const browserLocale = navigator.language || '';
  const baseLanguage = browserLocale.split('-')[0].toLowerCase();
  
  // Apply language rules:
  // - Chinese ('zh') defaults to Japanese
  // - Japanese ('ja') defaults to Japanese
  // - All others default to English
  const selectedLocale: LanguageCode = 
    ['zh', 'ja'].includes(baseLanguage) ? 'ja-JP' : 'en-US';

  // Save browser preference to server
  if (token) {
    try {
      await generalApi.updateUserLanguage(token, { language_code: selectedLocale });
    } catch (error) {
      console.error('Failed to save language preference:', error);
    }
  }

  return selectedLocale;
};
