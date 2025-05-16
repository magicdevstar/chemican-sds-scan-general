import { calculateFileHash } from '../../src/utils/hash-utils';

describe('hash-utils', () => {
  describe('calculateFileHash', () => {
    it('calculates SHA-256 hash correctly', async () => {
      const testContent = 'Test file content';
      const testFile = new File([testContent], 'test.txt', {
        type: 'text/plain',
      });

      const mockDigest = jest
        .fn()
        .mockResolvedValue(
          new Uint8Array([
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

      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          setTimeout(() => {
            const result = new ArrayBuffer(blob.size);
            const view = new Uint8Array(result);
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

      const hash = await calculateFileHash(testFile, mockWindow);

      const expectedHash =
        '4d967a30111bf29f0eba01c448b375c1629b2fed01cdfcc3aed91f1b57d5dd5e';

      expect(hash).toEqual(expectedHash);

      expect(mockFileReaderInstance.readAsArrayBuffer).toHaveBeenCalledWith(
        testFile
      );
      expect(mockDigest).toHaveBeenCalledWith(
        'SHA-256',
        expect.any(ArrayBuffer)
      );
    });

    it('returns null when crypto API is not available', async () => {
      const mockWindow = {} as Window & typeof globalThis;

      const testFile = new File(['test'], 'test.txt');
      const hash = await calculateFileHash(testFile, mockWindow);

      expect(hash).toBeNull();
    });

    it('returns null when crypto calculation fails', async () => {
      const testFile = new File(['test'], 'test.txt', { type: 'text/plain' });

      const mockDigest = jest.fn().mockRejectedValue(new Error('Crypto error'));
      const mockWindow = {
        crypto: {
          subtle: {
            digest: mockDigest,
          },
        },
      } as unknown as Window & typeof globalThis;

      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          setTimeout(() => {
            const result = new ArrayBuffer(blob.size);
            this.result = result;
            this.onload({ target: { result } });
          }, 0);
        }),
      };

      // @ts-ignore - setup mock FileReader
      global.FileReader = jest.fn(() => mockFileReaderInstance);

      const hash = await calculateFileHash(testFile, mockWindow);

      expect(hash).toBeNull();
    });

    it('rejects when FileReader encounters an error', async () => {
      const testFile = new File(['test'], 'test.txt', { type: 'text/plain' });

      const mockWindow = {
        crypto: {
          subtle: {
            digest: jest.fn(),
          },
        },
      } as unknown as Window & typeof globalThis;

      const mockFileReaderInstance = {
        onload: null as any,
        onerror: null as any,
        readAsArrayBuffer: jest.fn(function (this: any, blob: Blob) {
          setTimeout(() => {
            this.onerror(new Error('FileReader error'));
          }, 0);
        }),
      };

      // @ts-ignore - setup mock FileReader
      global.FileReader = jest.fn(() => mockFileReaderInstance);
      await expect(calculateFileHash(testFile, mockWindow)).rejects.toThrow();
    });
  });
});
