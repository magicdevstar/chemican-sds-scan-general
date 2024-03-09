<template>
  <section class="section05" id="s05">
    <div class="price-wrapper">
      <h2 class="content-title">{{ $t('top.tryForFreeHeader') }}</h2>
      <p class="content-description">
        {{ $t('top.tryForFreeMain') }}
      </p>

      <div class="prices">
        <div class="price price-1">
          <h3 class="price-title">
            <img src="/img/top/icon_flask01.min.png" />
            {{ $t('top.trialPlan') }}
          </h3>
          <p class="price-description">
            {{ $t('top.trialDescription1') }}
            <br />
            {{ $t('top.trialDescription2') }}
          </p>
          <p class="price-month">
            {{ $t('top.trialPrice') }}
          </p>

          <hr class="price-line" />

          <h4 class="price-detail-title">{{ $t('top.numberOfUpload') }}</h4>
          <p class="price-detail-content">{{ $t('top.trialNumberOfUpload') }}</p>

          <h4 class="price-detail-title">{{ $t('top.numberOfUsers') }}</h4>
          <p class="price-detail-content">{{ $t('top.trialNumberOfUsers') }}</p>

          <h4 class="price-detail-title">{{ $t('top.sdsStoragePeriod') }}</h4>
          <p class="price-detail-content">{{ $t('top.trialSdsStoragePeriod') }}</p>
          <!-- 日本語の時だけ表示 -->
          <template v-if="$i18n.locale === 'ja'">
            <router-link to="/signup" class="button price-button">
              {{ $t('top.tryForFree') }}
            </router-link>
          </template>
          <!-- その他の言語で表示 -->

          <template v-else>
            <router-link to="/en/contact" class="button price-button">
              {{ $t('top.contactUs') }}
            </router-link>
          </template>
        </div>

        <div class="price">
          <h3 class="price-title">
            <img src="/img/top/icon_flask02.min.png" />
            {{ $t('top.standardPlan') }}
          </h3>
          <p class="price-description">
            {{ $t('top.standardDescription1') }}
            <br />
            {{ $t('top.standardDescription2') }}
          </p>
          <p class="price-month">
            {{ $t('top.standardPrice') }}
          </p>

          <hr class="price-line" />

          <h4 class="price-detail-title">
            {{ $t('top.numberOfUpload') }}
          </h4>
          <p class="price-detail-content">
            {{ $t('top.standardNumberOfUpload') }}
          </p>

          <h4 class="price-detail-title">
            {{ $t('top.numberOfUsers') }}
          </h4>
          <p class="price-detail-content">
            {{ $t('top.standardNumberOfUsers') }}
          </p>
          <br>
          <br>
          <br>
          <!-- 日本語の時だけ表示 -->

          <template v-if="$i18n.locale === 'ja'">
            <a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
              class="button button_line price-button">
              {{ $t('top.contactUs') }}
            </a>
          </template>
          <!-- その他の言語で表示 -->

          <template v-else>
            <router-link to="/en/contact" class="button price-button">
              {{ $t('top.contactUs') }}
            </router-link>
          </template>
        </div>

        <div class="price">
          <h3 class="price-title">
            <img src="/img/top/icon_flask03.min.png" />
            {{ $t('top.customizePlan') }}
          </h3>
          <p class="price-description">
            {{ $t('top.customizeDescription1') }}
            <br />
            {{ $t('top.customizeDescription2') }}
          </p>
          <p class="price-month">
            {{ $t('top.customizePrice') }}
          </p>
          <hr class="price-line" />
          <h4 class="price-detail-title">
            {{ $t('top.customizeSample') }}
          </h4>
          <p class="price-detail-content">
            {{ $t('top.customizeText1') }}
          </p>
          <p class="price-detail-content">
            {{ $t('top.customizeText2') }}
          </p>
          <p class="price-detail-content">
            {{ $t('top.customizeText3') }}
          </p>
          <p class="price-detail-content">
            {{ $t('top.customizeText4') }}
          </p>
          <p class="price-detail-content">
            {{ $t('top.customizeText5') }}
          </p>
          <p class="price-detail-content">
            {{ $t('top.customizeText6') }}
          </p>

          <!-- 日本語の時だけ表示 -->

          <template v-if="$i18n.locale === 'ja'">
            <a target="_blank" href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
              class="button button_line price-button">
              {{ $t('top.contactUs') }}
            </a>
          </template>
          <!-- その他の言語で表示 -->

          <template v-else>
            <router-link to="/en/contact" class="button price-button">{{ $t('top.contactUs') }}</router-link>
          </template>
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
</template>

<style lang="scss" scoped>
.section05 {
  background-color: #eef8f6;
  padding: 0;
  width: 100%;
  position: relative;
  overflow: visible;
}

.price-wrapper {
  margin: 0 auto;
  padding: 71px 30px 133px;
  max-width: 1280px;
  text-align: center;
  position: relative;
  overflow: visible;
  z-index: 1;
}

.content-title {
  font-weight: 700;
  font-size: 30px;
  line-height: 143.3333333333%;
}

.content-description {
  margin-top: 19px;
  font-weight: 400;
  font-size: 16px;
  line-height: 143.75%;
}

.prices {
  margin-top: 53px;
  width: 100%;
  display: flex;
  justify-content: space-between;
}

.price {
  background: #ffffff;
  -webkit-box-shadow: 0px 4px 40px rgba(26, 60, 64, 0.12);
  box-shadow: 0px 4px 40px rgba(26, 60, 64, 0.12);
  padding: 43px 37px 43px;
  width: 380px;
  width: calc(33.3% - 20px);
  text-align: left;
  display: block;
}

.price-title {
  font-weight: 700;
  font-size: 24px;
  line-height: 145.8333333333%;
  color: #0f8277;
  display: flex;
  gap: 0 20px;
  align-items: center;

  img {
    width: 57px;
    height: 57px;
  }
}

.price-description {
  margin-top: 28px;
}

.price-month {
  margin-top: 7px;
  font-style: normal;
  font-weight: 700;
  font-size: 24px;
  line-height: 145.8333333333%;
}

.price-line {
  border-style: solid none none;
  border-width: 1px;
  border-color: #c1d3d2;
  margin: 28px 0 26px;
  width: 100%;
  height: 0;
  display: block;
}

.price-detail-title {
  font-style: normal;
  font-weight: 400;
  font-size: 16px;
  line-height: 143.75%;
  color: #5d6f68;
}

.price-detail-content {
  margin-top: 4px;
  font-style: normal;
  font-weight: 700;
  font-size: 18px;
  line-height: 144.4444444444%;

  &+.price-detail-title {
    margin-top: 20px;
  }
}

.price-button {
  margin-top: 45px;
}

.circle-1 {
  width: 30px;
  height: 30px;
  top: 136px;
  left: calc(50% - 699px);
}

.circle-2 {
  width: 41px;
  height: 41px;
  top: 191px;
  left: calc(50% - 729px);
}

.circle-3 {
  width: 241px;
  height: 241px;
  bottom: 0;
  left: calc(50% - 830px);
}

.circle-4 {
  width: 30px;
  height: 30px;
  top: 32px;
  left: calc(50% + 633px);
}

.circle-5 {
  width: 48px;
  height: 48px;
  top: 47px;
  left: calc(50% + 684px);
}

.circle-6 {
  width: 40px;
  height: 40px;
  bottom: 70px;
  left: calc(50% + 615px);
}

.circle-7 {
  width: 62px;
  height: 62px;
  bottom: 5px;
  left: calc(50% + 534px);
}

@media only screen and (max-width: 1440px) {
  .circle-1 {
    left: 21px;
  }

  .circle-2 {
    left: -9px;
  }

  .circle-3 {
    left: -110px;
  }

  .circle-4 {
    left: auto;
    right: 57px;
  }

  .circle-5 {
    left: auto;
    right: -12px;
  }

  .circle-6 {
    left: auto;
    right: 65px;
  }

  .circle-7 {
    left: auto;
    right: 124px;
  }
}

@media only screen and (max-width: 930px) {
  .prices {
    flex-wrap: wrap;
    justify-content: center;
    gap: 30px;
  }

  .price {
    max-width: calc(50% - 20px);
    width: 100%;
  }
}

@media only screen and (max-width: 699px) {
  .price-wrapper {
    padding: 51px 30px 60px;
  }

  .content-title {
    text-align: left;
  }

  .content-description {
    text-align: left;
  }

  .prices {
    margin-top: 36px;
    flex-direction: column;
    justify-content: center;
    gap: 30px 0;
  }

  .price {
    padding: 30px 35px 34px;
    max-width: 380px;
    width: 100%;
  }

  .circle-1 {
    display: none;
  }

  .circle-2 {
    display: none;
  }

  .circle-3 {
    display: none;
  }

  .circle-4 {
    display: none;
  }

  .circle-5 {
    display: none;
  }

  .circle-6 {
    bottom: 106px;
    left: auto;
    right: 18px;
  }

  .circle-7 {
    bottom: 41px;
    left: auto;
    right: 77px;
  }
}
</style>