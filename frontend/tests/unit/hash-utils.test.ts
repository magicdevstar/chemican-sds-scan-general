import { calculateFileHash } from '../../src/utils/hash-utils';

describe('hash-utils', () => {
  describe('calculateFileHash', () => {
    it('calculates SHA-256 hash correctly', async () => {
      // Create a test file with known content
      const testContent = 'Test file content';
      const testFile = new File([testContent], 'test.txt', {
        type: 'text/plain',
      });

      // Create a mock window object with crypto API
      const mockDigest = jest.fn().mockResolvedValue(
        new Uint8Array([
          // This is a predefined hash value for testing
          0x4d, 0x96, 0x7a, 0x30, 0x11, 0x1b, 0xf2, 0x9f, 0x0e, 0xba, 0x01,
          0xc4, 0x48, 0xb3, 0x75, 0xc1, 0x62, 0x9b, 0x2f, 0xed, 0x01, 0xcd,
          0xfc, 0xc3, 0xae, 0xd9, 0x1f, 0x1b, 0x57, 0xd5, 0xdd, 0x5e,
        ]).buffer
      );

      const mockWindow = {
        crypto: {
          subtle: {
            digest: mockDigest,
          },
        },
      } as unknown as Window & typeof globalThis;

      // Mock FileReader API
      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          // Simulate successful read
          setTimeout(() => {
            const result = new ArrayBuffer(blob.size);
            const view = new Uint8Array(result);
            // Fill the buffer with the content from the blob
            for (let i = 0; i < blob.size; i++) {
              view[i] = testContent.charCodeAt(i % testContent.length);
            }

            this.result = result;
            this.onload({ target: { result } });
          }, 0);
        }),
      };

      // @ts-ignore - setup mock FileReader
      global.FileReader = jest.fn(() => mockFileReaderInstance);

      // Execute test with our mock window
      const hash = await calculateFileHash(testFile, mockWindow);

      // Expected hash for "Test file content"
      const expectedHash =
        '4d967a30111bf29f0eba01c448b375c1629b2fed01cdfcc3aed91f1b57d5dd5e';

      // Verify hash calculation
      expect(hash).toEqual(expectedHash);

      // Verify FileReader was used correctly
      expect(mockFileReaderInstance.readAsArrayBuffer).toHaveBeenCalledWith(
        testFile
      );

      // Verify crypto.subtle.digest was called with correct parameters
      expect(mockDigest).toHaveBeenCalledWith(
        'SHA-256',
        expect.any(ArrayBuffer)
      );
    });

    it('returns null when crypto API is not available', async () => {
      // Create a mock window without crypto API
      const mockWindow = {} as Window & typeof globalThis;

      const testFile = new File(['test'], 'test.txt');
      const hash = await calculateFileHash(testFile, mockWindow);

      // Verify null is returned when crypto API is missing
      expect(hash).toBeNull();
    });

    it('returns null when crypto calculation fails', async () => {
      const testFile = new File(['test'], 'test.txt', { type: 'text/plain' });

      // Create a mock window with failing crypto API
      const mockDigest = jest.fn().mockRejectedValue(new Error('Crypto error'));
      const mockWindow = {
        crypto: {
          subtle: {
            digest: mockDigest,
          },
        },
      } as unknown as Window & typeof globalThis;

      // Mock FileReader API
      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          // Simulate successful read
          setTimeout(() => {
            const result = new ArrayBuffer(blob.size);
            this.result = result;
            this.onload({ target: { result } });
          }, 0);
        }),
      };

      // @ts-ignore - setup mock FileReader
      global.FileReader = jest.fn(() => mockFileReaderInstance);

      // Execute test with mock window
      const hash = await calculateFileHash(testFile, mockWindow);

      // Verify null is returned on crypto error
      expect(hash).toBeNull();
    });

    it('rejects when FileReader encounters an error', async () => {
      const testFile = new File(['test'], 'test.txt', { type: 'text/plain' });

      // Mock window with crypto
      const mockWindow = {
        crypto: {
          subtle: {
            digest: jest.fn(),
          },
        },
      } as unknown as Window & typeof globalThis;

      // Mock FileReader with error
      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          // Simulate error
          setTimeout(() => {
            this.onerror(new Error('FileReader error'));
          }, 0);
        }),
      };

      // @ts-ignore - setup mock FileReader
      global.FileReader = jest.fn(() => mockFileReaderInstance);

      // Test should reject
      await expect(calculateFileHash(testFile, mockWindow)).rejects.toThrow();
    });
  });
});
