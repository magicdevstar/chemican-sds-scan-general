<template>
  <v-col class="recovery-codes-board">
    <!-- Instruction Text -->
    <v-row class="instruction-text">
      <span>
        アカウントがロックアウトされた場合に復元できるように、
        <br />
        リカバリーコードを安全な場所に保存してください
      </span>
    </v-row>

    <!-- Recovery Codes Display -->
    <v-row class="recovery-codes-container" justify="center">
      <v-sheet class="recovery-codes-sheet" elevation="1">
        <v-row>
          <v-col
            v-for="(code, index) in recoveryCodes"
            :key="index"
            cols="12"
            md="6"
            lg="4"
            class="code-col"
          >
            <v-card class="code-card" outlined>
              <v-card-text class="code-text">{{ code }}</v-card-text>
            </v-card>
          </v-col>
        </v-row>
      </v-sheet>
    </v-row>

    <!-- Action Buttons -->
    <v-row class="action-buttons" justify="center">
      <v-btn color="primary" @click="downloadCodes">
        <v-icon left>mdi-download</v-icon>
        ダウンロード
      </v-btn>
      <v-btn color="primary" @click="copyCodes">
        <v-icon left>mdi-content-copy</v-icon>
        コードをコピーする
      </v-btn>
      <v-btn color="primary" @click="regenerateCodes">
        <v-icon left>mdi-refresh</v-icon>
        コードを再生成する
      </v-btn>
    </v-row>

    <!-- Navigation Link -->
    <v-row class="navigation-link" justify="center">
      <v-btn text color="primary" @click="goToNextStep">
        次へ
        <v-icon right>mdi-arrow-right</v-icon>
      </v-btn>
    </v-row>
  </v-col>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import router from '@/router';

// Recovery codes data
const recoveryCodes = ref([
  '8F3G-2K7L-9M1P',
  '4B6N-7V2D-5S8Q',
  '3J9H-6T1Z-2X5C',
  '7P2L-4M8K-9N3B',
  '5D6S-1Q4W-8E7R',
  '2Z3X-6C9V-1B4N',
  '9M5P-2L8K-7J3H',
  '6T1Z-3X5C-4B7N',
  '8E7R-5D6S-1Q4W',
  '2K7L-9M1P-8F3G',
  '7P2L-4O8K-9N3B',
  '9T1Z-3X5C-4B7N',
]);

// Download recovery codes as a text file
const downloadCodes = () => {
  const blob = new Blob([recoveryCodes.value.join('\n')], {
    type: 'text/plain;charset=utf-8',
  });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = 'recovery-codes.txt';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
};

// Copy recovery codes to clipboard
const copyCodes = async () => {
  try {
    await navigator.clipboard.writeText(recoveryCodes.value.join('\n'));
    showSnackbar('コードがクリップボードにコピーされました');
  } catch (err) {
    showSnackbar('コードのコピーに失敗しました');
  }
};

// Regenerate recovery codes
const regenerateCodes = () => {
  // Simulate fetching new codes from an API or generating them
  // recoveryCodes.value = Array.from({ length: 10 }, generateRecoveryCode);
  showSnackbar('新しいコードが生成されました');
};

// Navigate to the next step/page
const goToNextStep = () => {
  router.push({ name: 'login' });
};

// Utility function to generate a single recovery code
// function generateRecoveryCode() {
//   const segments = [];
//   const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
//   for (let i = 0; i < 3; i++) {
//     let segment = '';
//     for (let j = 0; j < 4; j++) {
//       segment += characters.charAt(
//         Math.floor(Math.random() * characters.length)
//       );
//     }
//     segments.push(segment);
//   }
//   return segments.join('-');
// }

// Snackbar for user feedback
const snackbar = ref({
  show: false,
  message: '',
});

const showSnackbar = (message: string) => {
  snackbar.value.message = message;
  snackbar.value.show = true;
};
</script>

<style scoped lang="scss">
.recovery-codes-board {
  margin-top: 10vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 0 2rem;
  gap: 3rem;
  text-align: center;
}

.instruction-text span {
  font-size: 1.2rem;
  line-height: 1.5;
  color: #333;
}

.recovery-codes-container {
  width: 100%;
  max-width: 800px;
}

.recovery-codes-sheet {
  padding: 2rem;
  background-color: #f5f5f5;
  border-radius: 8px;
}

.code-col {
  margin-bottom: 1rem;
}

.code-card {
  background-color: #fff;
  border-radius: 4px;
}

.code-text {
  font-family: 'Courier New', Courier, monospace;
  font-size: 1.1rem;
  color: #000;
  text-align: center;
}

.action-buttons {
  display: flex;
  gap: 1rem;
}

.navigation-link {
  margin-top: 2rem;
}
</style>
