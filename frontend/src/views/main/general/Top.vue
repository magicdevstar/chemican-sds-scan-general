<template>
  <main class="top">
    <section class="first-visual" id="s01">
      <div class="first-visual--wrap">
        <div class="first-visual--main">
          <h1>{{ $t('top.sdsInformation1') }}<br>{{ $t('top.sdsInformation2') }} </h1>
          <p class="read">{{ $t('top.supportDescription1') }}<br>{{ $t('top.supportDescription2') }}<br>{{ $t('top.supportDescription3') }}</p>
          <ul class="first-visual--button">
            <!-- 日本語の時だけ表示 -->
            <template v-if="$i18n.locale === 'ja'">
              <li><router-link to="/signup" class="button">{{ $t('top.tryForFree') }}</router-link></li>
              <li><router-link to="/inquiry" class="button button_line">{{ $t('top.downloadMaterials') }}</router-link></li>
            </template>
            <!-- その他の言語で表示 -->
            <template v-else>
              <li><router-link to="/en/contact" class="button">{{ $t('top.contactUs') }}</router-link></li>
            </template>
          </ul>
        </div>
        <div class="first-visual--picture">
          <div :class="$i18n.locale === 'ja' ? 'first-visual--picture--wrap' : 'first-visual--picture--wrap-en'">
            <!-- 日本語の時だけ表示 -->
            <template v-if="$i18n.locale === 'ja'">
              <a href="/files/sample.xlsx" target="_blank" class="first-visual--picture--pop first-visual--picture--pop_1">
                <img src="/img/top/icon_download.min.png" alt="" width="57" height="57" />
                <div>
                  <h2>{{ $t('top.downloadExcel') }}</h2>
                  <p>{{ $t('top.viewSample') }}</p>
                </div>
              </a>
            </template>
            <router-link :to="{ name: 'top', hash: '#s03' }" class="first-visual--picture--pop first-visual--picture--pop_2">
              <img src="/img/top/icon_data.min.png" alt="" width="57" height="57" />
              <div>
                <h2>{{ $t('top.dataizeSevenChapters') }}</h2>
                <p>{{ $t('top.itemList') }}</p>
              </div>
            </router-link>
          </div>
        </div>
      </div>
      <div class="bg-circle first-visual--bg1"></div>
      <div class="bg-circle first-visual--bg2"></div>
      <div class="bg-circle first-visual--bg3"></div>
      <div class="bg-circle first-visual--bg4"></div>
      <div class="bg-circle first-visual--bg5"></div>
      <div class="bg-circle first-visual--bg6"></div>
      <div class="bg-circle first-visual--bg7"></div>
      <div class="bg-circle first-visual--bg8"></div>
      <div class="bg-circle first-visual--bg9"></div>
    </section>

    <section class="beginning" id="s02">
      <div class="beginning--wrap">
        <h2>{{ $t('top.chemicalManagement') }}</h2>
        <p>{{ $t('top.sdsManagement1') }}<br>{{ $t('top.sdsManagement2') }}<br>{{ $t('top.sdsManagement3') }}<br>{{ $t('top.sdsManagement4') }}</p>
        <div class="beginning--image"><img src="/img/top/beginning_01.min.png" alt="" width="513" height="513" /></div>
        <h2>{{ $t('top.accurateDataization') }}</h2>
        <p>{{ $t('top.dataizationDescription1') }}<br>{{ $t('top.dataizationDescription2') }}<br>{{ $t('top.dataizationDescription3') }}</p>
        <br />
        <p><span class="font-weight-bold">{{ $t('top.companyTestimonials') }}</span>
          <div class="testimonial-wrapper">
            <img src="/img/top/kao_logo.png" />
            <img src="/img/top/tok_logo.png" />
            <img src="/img/top/emtr_logo.png" />
          </div>
          <div class="testimonial-wrapper">
            <img src="/img/top/suwa_logo.png" />
            <img src="/img/top/shinagawa_logo.png" />
            <img src="/img/top/kishu_logo.png" />
          </div>
        </p>
      </div>
      <div class="bg-circle beginning--bg1"></div>
      <div class="bg-circle beginning--bg2"></div>
      <div class="bg-circle beginning--bg3"></div>
      <div class="bg-circle beginning--bg4"></div>
    </section>

    <section class="digitization" id="s03">
      <div class="digitization--wrap">
        <h2>{{ $t('top.sdsDataization') }}</h2>
        <p class="read">{{ $t('top.languageSupport') }}</p>

        <!-- 各章のデータ化に関する内容 -->
        <div class="digitization--chapter" v-for="chapter in $t('top.chapters')" :key="chapter.id">
          <h3>
            <span :class="$i18n.locale === 'ja' ? 'digitization--chapter--num' : 'digitization--chapter--num-en'">{{ chapter.number }}</span>
            <span :class="$i18n.locale === 'ja' ? 'digitization--chapter--title' : 'digitization--chapter--title-en'">{{ chapter.title }}</span>
          </h3>
          <p>{{ chapter.description }}</p>
        </div>

        <div class="digitization--point">
          <div class="digitization--point--section">
            <img
              src="/img/top/icon_search.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{ $t('top.convenientSearch') }}</h3>
              <p>
                {{ $t('top.searchDescription1') }}
                <br />{{ $t('top.searchDescription2') }}
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_download.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{$t('top.batchDownload')}}</h3>
              <p>
                {{ $t('top.batchDownloadDescription1')}}<br /><a
                  href="/files/sample.xlsx"
                  target="_blank"
                  >{{ $t('top.batchDownloadDescription2')}}</a
                >
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_write.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{$t('top.manualEditing')}}</h3>
              <p>
                {{$t('top.manualEditingDescription1')}}<br />{{$t('top.manualEditingDescription2')}}
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_lock.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{$t('top.securityMeasures')}}</h3>
              <p>
                {{$t('top.securityMeasuresDescription1')}}<br />{{$t('top.securityMeasuresDescription2')}}
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_attention.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{$t('top.legalCheck')}}</h3>
              <p>
                {{$t('top.legalCheckDescription1')}}
              </p>
            </div>
          </div>

          <div class="digitization--point--section">
            <img
              src="/img/top/icon_clock.min.png"
              alt=""
              width="57"
              height="57"
            />
            <div>
              <h3>{{$t('top.sdsUpdateAlert')}}</h3>
              <p>
                {{$t('top.sdsUpdateAlertDescription1')}}<br />{{$t('top.sdsUpdateAlertDescription2')}}
              </p>
            </div>
          </div>
        </div>
      </div>
      <div class="bg-circle digitization--bg1"></div>
      <div class="bg-circle digitization--bg2"></div>
      <div class="bg-circle digitization--bg3"></div>
      <div class="bg-circle digitization--bg4"></div>
      <div class="bg-circle digitization--bg5"></div>
      <div class="bg-circle digitization--bg6"></div>
      <div class="bg-circle digitization--bg7"></div>
      <div class="bg-circle digitization--bg8"></div>
    </section>

    <section class="choose" id="s04">
      <div class="choose--wrap">
        <h2>{{$t('top.reasonsToChoose')}}</h2>
        <p class="choose--read">
          {{$t('top.dataAccuracy')}}
        </p>

        <div class="choose--point">
          <div class="choose--point--section choose--point--section_1">
            <h3>{{$t('top.sdsUpload')}}</h3>
            <p>
              {{$t('top.sdsUploadDescription1')}}<br />{{$t('top.sdsUploadDescription2')}}
            </p>
          </div>
          <div class="choose--point--section choose--point--section_2">
            <h3>{{$t('top.aiOcr')}}</h3>
            <p>
              {{$t('top.aiOcrDescription1')}}<br />{{$t('top.aiOcrDescription2')}}
            </p>
          </div>
          <div class="choose--point--section choose--point--section_3">
            <h3>{{$t('top.manualCheck')}}</h3>
            <p>
              {{$t('top.manualCheckDescription1')}}
            </p>
          </div>
        </div>
      </div>
      <div class="bg-circle choose--bg1"></div>
      <div class="bg-circle choose--bg2"></div>
    </section>

    <section class="price" id="s05">
      <div class="price--wrap">
        <h2>{{$t('top.tryForFreeHeader')}}</h2>
        <p>
          {{$t('top.tryForFreeMain')}}
        </p>

        <div class="price--cose">
          <div class="price--cose--section price--cose--section_1">
            <h3>{{$t('top.trialPlan')}}</h3>
            <p class="price--cose--read">
              {{$t('top.trialDescription1')}}<br />{{$t('top.trialDescription2')}}
            </p>
            <p class="price--cose--month">{{$t('top.trialPrice')}}</p>

            <hr />

            <h4>{{$t('top.numberOfUpload')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.trialNumberOfUpload')}}</p>

            <h4>{{$t('top.numberOfUsers')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.trialNumberOfUsers')}}</p>

            <h4>{{$t('top.sdsStoragePeriod')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.trialSdsStoragePeriod')}}</p>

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
            <h3>{{$t('top.standardPlan')}}</h3>
            <p class="price--cose--read">
              {{$t('top.standardDescription1')}}<br />{{$t('top.standardDescription2')}}
            </p>
            <p class="price--cose--month">{{$t('top.standardPrice')}}</p>

            <hr />

            <h4>{{$t('top.numberOfUpload')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.standardNumberOfUpload')}}</p>

            <h4>{{$t('top.numberOfUsers')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.standardNumberOfUsers')}}</p>
            <br><br><br>
            <p class="price--cose--button">
              <!-- 日本語の時だけ表示 -->
              <template v-if="$i18n.locale === 'ja'">
                <li><a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new" class="button button_line">{{ $t('top.contactUs') }}</a></li>
              </template>
              <!-- その他の言語で表示 -->
              <template v-else>
                <li><router-link to="/en/contact" class="button">{{ $t('top.contactUs') }}</router-link></li>
              </template>
            </p>
          </div>

          <div class="price--cose--section price--cose--section_3">
            <h3>{{$t('top.customizePlan')}}</h3>
            <p class="price--cose--read">
              {{$t('top.customizeDescription1')}}<br />{{$t('top.customizeDescription2')}}
            </p>
            <p class="price--cose--month">{{$t('top.customizePrice')}}</p>

            <hr />

            <h4>{{$t('top.customizeSample')}}</h4>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText1')}}</p>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText2')}}</p>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText3')}}</p>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText4')}}</p>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText5')}}</p>
            <p class="price--cose--detail mt-1">{{$t('top.customizeText6')}}</p>

            <p class="price--cose--button">
              <!-- 日本語の時だけ表示 -->
              <template v-if="$i18n.locale === 'ja'">
                <li><a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new" class="button button_line">{{ $t('top.contactUs') }}</a></li>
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

<script setup lang="ts"></script>

<style>
.testimonial-wrapper {
  margin-top: 10px;
}
.testimonial-wrapper img {
  height: 25px;
  margin-right: 20px;
  margin-bottom: 10px;
}
</style>
