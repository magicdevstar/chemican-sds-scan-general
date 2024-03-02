<template>
  <main class="top">
    <Section01 />
    <Section02 />
    <Section03 />
    <section class="choose" id="s04">
      <div class="choose--wrap">
        <h2>{{ $t('top.reasonsToChoose') }}</h2>
        <p class="choose--read">
          {{ $t('top.dataAccuracy') }}
        </p>

        <div class="choose--point">
          <div class="choose--point--section choose--point--section_1">
            <h3>{{ $t('top.sdsUpload') }}</h3>
            <p>
              {{ $t('top.sdsUploadDescription1') }}<br />{{ $t('top.sdsUploadDescription2') }}
            </p>
          </div>
          <div class="choose--point--section choose--point--section_2">
            <h3>{{ $t('top.aiOcr') }}</h3>
            <p>
              {{ $t('top.aiOcrDescription1') }}<br />{{ $t('top.aiOcrDescription2') }}
            </p>
          </div>
          <div class="choose--point--section choose--point--section_3">
            <h3>{{ $t('top.manualCheck') }}</h3>
            <p>
              {{ $t('top.manualCheckDescription1') }}
            </p>
          </div>
        </div>
      </div>
      <div class="bg-circle choose--bg1"></div>
      <div class="bg-circle choose--bg2"></div>
    </section>

    <section class="price" id="s05">
      <div class="price--wrap">
        <h2>{{ $t('top.tryForFreeHeader') }}</h2>
        <p>
          {{ $t('top.tryForFreeMain') }}
        </p>

        <div class="price--cose">
          <div class="price--cose--section price--cose--section_1">
            <h3>{{ $t('top.trialPlan') }}</h3>
            <p class="price--cose--read">
              {{ $t('top.trialDescription1') }}<br />{{ $t('top.trialDescription2') }}
            </p>
            <p class="price--cose--month">{{ $t('top.trialPrice') }}</p>

            <hr />

            <h4>{{ $t('top.numberOfUpload') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.trialNumberOfUpload') }}</p>

            <h4>{{ $t('top.numberOfUsers') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.trialNumberOfUsers') }}</p>

            <h4>{{ $t('top.sdsStoragePeriod') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.trialSdsStoragePeriod') }}</p>

            <p class="price--cose--button">
              <!-- 日本語の時だけ表示 -->
              <template v-if="$i18n.locale === 'ja'">
                <li><router-link to="/signup" class="button">{{ $t('top.tryForFree') }}</router-link></li>
              </template>
              <!-- その他の言語で表示 -->

              <template v-else>
                <li><router-link to="/en/contact" class="button">{{ $t('top.contactUs') }}</router-link></li>
              </template>
            </p>
          </div>

          <div class="price--cose--section price--cose--section_2">
            <h3>{{ $t('top.standardPlan') }}</h3>
            <p class="price--cose--read">
              {{ $t('top.standardDescription1') }}<br />{{ $t('top.standardDescription2') }}
            </p>
            <p class="price--cose--month">{{ $t('top.standardPrice') }}</p>

            <hr />

            <h4>{{ $t('top.numberOfUpload') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.standardNumberOfUpload') }}</p>

            <h4>{{ $t('top.numberOfUsers') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.standardNumberOfUsers') }}</p>
            <br><br><br>
            <p class="price--cose--button">
              <!-- 日本語の時だけ表示 -->

              <template v-if="$i18n.locale === 'ja'">
                <li><a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                    class="button button_line">{{ $t('top.contactUs') }}</a></li>
              </template>
              <!-- その他の言語で表示 -->

              <template v-else>
                <li><router-link to="/en/contact" class="button">{{ $t('top.contactUs') }}</router-link></li>
              </template>
            </p>
          </div>

          <div class="price--cose--section price--cose--section_3">
            <h3>{{ $t('top.customizePlan') }}</h3>
            <p class="price--cose--read">
              {{ $t('top.customizeDescription1') }}<br />{{ $t('top.customizeDescription2') }}
            </p>
            <p class="price--cose--month">{{ $t('top.customizePrice') }}</p>

            <hr />

            <h4>{{ $t('top.customizeSample') }}</h4>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText1') }}</p>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText2') }}</p>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText3') }}</p>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText4') }}</p>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText5') }}</p>
            <p class="price--cose--detail mt-1">{{ $t('top.customizeText6') }}</p>

            <p class="price--cose--button">
              <!-- 日本語の時だけ表示 -->

              <template v-if="$i18n.locale === 'ja'">
                <li><a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                    class="button button_line">{{ $t('top.contactUs') }}</a></li>
              </template>
              <!-- その他の言語で表示 -->

              <template v-else>
                <li><router-link to="/en/contact" class="button">{{ $t('top.contactUs') }}</router-link></li>
              </template>
            </p>
          </div>
        </div>
      </div>
      <div class="bg-circle price--bg1"></div>
      <div class="bg-circle price--bg2"></div>
      <div class="bg-circle price--bg3"></div>
      <div class="bg-circle price--bg4"></div>
      <div class="bg-circle price--bg5"></div>
      <div class="bg-circle price--bg6"></div>
      <div class="bg-circle price--bg7"></div>
    </section>
  </main>
</template>

<script setup lang="ts">
import Section01 from '@/views/components/views/top/Section01.vue';
import Section02 from '@/views/components/views/top/Section02.vue';
import Section03 from '@/views/components/views/top/Section03.vue';
</script>
