/**
 * Calculates SHA-256 hash of a file. This is intended to be used in the browser.
 * @param file The file to calculate the hash for
 * @param windowObj The window object (optional, defaults to global window)
 * @returns A promise that resolves to the hash as a hex string, or null if the crypto API is not available
 */
export const calculateFileHash = async (
  file: File,
  windowObj: Window & typeof globalThis = window
): Promise<string | null> => {
  // Check if crypto API is available
  if (!windowObj.crypto || !windowObj.crypto.subtle) {
    console.warn('Crypto API is not available in this browser');
    return null;
  }

  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = async (e) => {
      try {
        const arrayBuffer = e.target?.result as ArrayBuffer;
        const hashBuffer = await windowObj.crypto.subtle.digest(
          'SHA-256',
          arrayBuffer
        );
        const hashArray = Array.from(new Uint8Array(hashBuffer));
        const hashHex = hashArray
          .map((b) => b.toString(16).padStart(2, '0'))
          .join('');
        resolve(hashHex);
      } catch (error) {
        console.error('Hash calculation error:', error);
        // In case of any other crypto-related errors, also return null
        resolve(null);
      }
    };
    reader.onerror = (error) => reject(error);
    reader.readAsArrayBuffer(file);
  });
};
