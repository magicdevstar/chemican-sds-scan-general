// Define the available language values as a type
export type LanguageCode = 'ja-JP' | 'en-US';

export interface UserLanguageUpdate {
    locale: LanguageCode;
}
  
export interface UserLanguageResponse {
    locale: LanguageCode;
    allowed_values: LanguageCode[];
}