<template>
  <v-col class="phone-auth-board">
    <v-row class="phone-number-input">
      <label for="phone" class="label">電話番号</label>
      <div class="phone-input-group">
        <v-select
          v-model="selectedCountry"
          :items="countryCodes"
          class="country-code-dropdown"
          label="国コード"
          hide-details
          item-value="code"
          item-text="dial_code"
          return-object
        >
          <template #selection="{ item }">
            <span v-if="item">
              <vue-country-flag :country="item.code" />
              {{ item.dial_code }}
            </span>
            <span v-else> Select Country </span>
          </template>
          <!-- Item Slot -->
          <template #item="{ item, attrs, on }">
            <v-list-item v-bind="attrs" v-on="on">
              <v-list-item-content>
                <v-list-item-title>
                  <v-row no-gutters>
                    <vue-country-flag :country="item.code" />
                    {{ item.name }} ({{ item.dial_code }})
                  </v-row>
                </v-list-item-title>
              </v-list-item-content>
            </v-list-item>
          </template>
        </v-select>
        <v-text-field
          id="phone"
          v-model="phoneNumber"
          class="phone"
          placeholder="電話番号"
          hide-details="auto"
          :error="phoneNumberError"
          :error-messages="phoneNumberError ? '無効な電話番号です' : ''"
        ></v-text-field>
      </div>
      <p class="disclaimer">税金やデータ料金が適用される場合があります</p>
    </v-row>

    <v-row class="auth-submit">
      <v-btn color="primary" @click="validateAndSendCode"> コードを送信 </v-btn>
    </v-row>
  </v-col>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import VueCountryFlag from 'vue-country-flag';

const emits = defineEmits(['sendCode']);

// State management for the selected country and phone number
const selectedCountry = ref({
  name: 'Japan',
  code: 'JP',
  dial_code: '+81',
});
const phoneNumber = ref('');
const phoneNumberError = ref(false);

// List of countries with their respective codes
const countryCodes = ref([
  { name: 'Japan', code: 'JP', dial_code: '+81' },
  { name: 'United States', code: 'US', dial_code: '+1' },
  { name: 'United Kingdom', code: 'GB', dial_code: '+44' },
  { name: 'India', code: 'IN', dial_code: '+91' },
  { name: 'Australia', code: 'AU', dial_code: '+61' },
  { name: 'Canada', code: 'CA', dial_code: '+1' },
  { name: 'China', code: 'CN', dial_code: '+86' },
  { name: 'Germany', code: 'DE', dial_code: '+49' },
  { name: 'France', code: 'FR', dial_code: '+33' },
  { name: 'Brazil', code: 'BR', dial_code: '+55' },
  { name: 'South Africa', code: 'ZA', dial_code: '+27' },
  { name: 'Russia', code: 'RU', dial_code: '+7' },
  { name: 'Mexico', code: 'MX', dial_code: '+52' },
  { name: 'Italy', code: 'IT', dial_code: '+39' },
  { name: 'Spain', code: 'ES', dial_code: '+34' },
  { name: 'Sweden', code: 'SE', dial_code: '+46' },
  { name: 'Netherlands', code: 'NL', dial_code: '+31' },
  { name: 'New Zealand', code: 'NZ', dial_code: '+64' },
  { name: 'Switzerland', code: 'CH', dial_code: '+41' },
  { name: 'Turkey', code: 'TR', dial_code: '+90' },
  { name: 'Singapore', code: 'SG', dial_code: '+65' },
  { name: 'Saudi Arabia', code: 'SA', dial_code: '+966' },
  { name: 'Argentina', code: 'AR', dial_code: '+54' },
  { name: 'Malaysia', code: 'MY', dial_code: '+60' },
  { name: 'Thailand', code: 'TH', dial_code: '+66' },
]);

// Function to validate the phone number
const validatePhoneNumber = () => {
  const phoneRegex = /^[0-9]{10,15}$/;
  phoneNumberError.value = !phoneRegex.test(phoneNumber.value);
  return !phoneNumberError.value;
};

// Function to handle sending the code with validation
const validateAndSendCode = () => {
  if (validatePhoneNumber()) {
    const fullPhoneNumber = `${selectedCountry.value.dial_code}${phoneNumber.value}`;
    emits('sendCode', fullPhoneNumber);
  }
};
</script>

<style scoped lang="scss">
.phone-auth-board {
  margin-top: 14vh;
  display: flex;
  flex-direction: column;
  flex-direction: column;
  align-items: flex-start;
  padding: 0px;
}

.phone-number-input {
  display: flex;
  flex-direction: column;
  gap: 1vh;
}

.phone-input-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.phone {
  width: 358px;
  background-color: rgba(0, 0, 0, 0.06);
}

.country-code-dropdown {
  width: 121px;
  background-color: rgba(0, 0, 0, 0.06);
}

.v-select__selections > span,
.v-list-item__title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.vue-country-flag {
  width: 20px;
  margin-right: 8px;
}

.disclaimer {
  margin-top: 20px;
  font-size: 14px;
  color: rgba(153, 154, 154, 1);
}

.auth-submit {
  display: flex;
  justify-content: flex-start;
}

.phone-auth-board > .row,
.phone-auth-board > .row > .col {
  padding: 0px !important;
  margin: 0px !important;
  flex: 0;
}
</style>
