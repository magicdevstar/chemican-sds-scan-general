// Define the available language values as a type
export type LanguageCode = 'ja-JP' | 'en-US';

export interface UserLanguageUpdate {
    language_code: LanguageCode;
}
  
export interface UserLanguageResponse {
    language_code: LanguageCode | null;
    allowed_values: LanguageCode[];
}