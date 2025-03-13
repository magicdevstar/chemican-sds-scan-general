// Define the available language values as a type
export type Locale = 'ja-JP' | 'en-US';

export interface UserLanguageUpdate {
    locale: Locale;
}
  
export interface UserLanguageResponse {
    locale: Locale;
    allowed_values: Locale[];
}