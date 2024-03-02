<template>
  <section class="section-01" id="s01">
    <div class="content-wrapper">
      <div class="main-content">
        <h1 class="content-title">
          {{ $t('top.sdsInformation1') }}
          <br />
          {{ $t('top.sdsInformation2') }}
        </h1>
        <p class="description">
          {{ $t('top.supportDescription1') }}
          <br />
          {{ $t('top.supportDescription2') }}
          <br />
          {{ $t('top.supportDescription3') }}
        </p>
        <ul class="button-wrapper">
          <!-- 日本語の時だけ表示 -->
          <template v-if="$i18n.locale === 'ja'">
            <li>
              <router-link to="/signup" class="button">
                {{ $t('top.tryForFree') }}
              </router-link>
            </li>
            <li>
              <router-link to="/inquiry" class="button button_line">
                {{ $t('top.downloadMaterials') }}
              </router-link>
            </li>
          </template>
          <!-- その他の言語で表示 -->

          <template v-else>
            <li>
              <router-link to="/en/contact" class="button">
                {{ $t('top.contactUs') }}
              </router-link>
            </li>
          </template>
        </ul>
      </div>
      <div class="picture-content">
        <div :class="['back-image', $i18n.locale === 'ja' ? 'ja-image' : 'en-image']">
          <!-- 日本語の時だけ表示 -->

          <template v-if="$i18n.locale === 'ja'">
            <a href="/files/sample.xlsx" target="_blank" class="popup-image popup-1">
              <img src="/img/top/icon_download.min.png" alt="" />
              <div>
                <h2 class="popup-title">{{ $t('top.downloadExcel') }}</h2>
                <p class="popup-description">{{ $t('top.viewSample') }}</p>
              </div>
            </a>
          </template>
          <router-link :to="{ name: 'top', hash: '#s03' }" class="popup-image popup-2">
            <img src="/img/top/icon_data.min.png" alt="" />
            <div>
              <h2 class="popup-title">{{ $t('top.dataizeSevenChapters') }}</h2>
              <p class="popup-description">{{ $t('top.itemList') }}</p>
            </div>
          </router-link>
        </div>
      </div>
    </div>
    <div class="bg-circle circle-1"></div>
    <div class="bg-circle circle-2"></div>
    <div class="bg-circle circle-3"></div>
    <div class="bg-circle circle-4"></div>
    <div class="bg-circle circle-5"></div>
    <div class="bg-circle circle-6"></div>
    <div class="bg-circle circle-7"></div>
    <div class="bg-circle circle-8"></div>
    <div class="bg-circle circle-9"></div>
  </section>
</template>

<style lang="scss" scoped>
.section-01 {
  background-color: #eef8f6;
  padding: 145px 0 82px;
  width: 100%;
  position: relative;
  overflow: visible;
}

.content-wrapper {
  margin: 0 auto;
  max-width: 1440px;
  z-index: 1;
  display: flex;
  position: relative;
}

.main-content {
  min-width: 595px;
  width: 595px;
  text-align: left;
  position: relative;
  padding: 60px 20px 60px 108px;
  justify-self: right;

  .content-title {
    font-weight: 700;
    font-size: 46px;
    line-height: 145.652173913%;
  }

  .description {
    margin-top: 29px;
    font-weight: 400;
    font-size: 16px;
    line-height: 143.75%;
  }

  .button-wrapper {
    margin-top: 28px;
    display: flex;
    gap: 0 18px;
    padding-left: 0px !important;
  }
}

.picture-content {
  width: 100%;
  position: relative;
  overflow: visible;

  .back-image {
    background-size: 814px auto;
    background-repeat: no-repeat;
    max-width: 814px;
    width: 100%;
    height: 540px;
    text-align: left;
    position: relative;
    overflow: visible;
  }

  .ja-image {
    background-image: url(/img/top/first-visual.min.png);

  }

  .en-image {
    background-image: url(/img/top/first-visual.en.png);
  }

  .popup-image {
    background: #fff;
    -webkit-box-shadow: 0px 4px 40px rgba(26, 60, 64, 0.12);
    box-shadow: 0px 4px 40px rgba(26, 60, 64, 0.12);
    border-radius: 12px;
    padding: 20px;
    width: 360px;
    text-align: left;
    text-decoration: none;
    display: flex;
    align-items: center;
    gap: 0 15px;
    position: absolute;
    z-index: 1;

    .popup-title {
      font-weight: 700;
      font-size: 14px;
      line-height: 23px;
      text-decoration: none;
      color: #5d6f68;
    }

    .popup-description {
      margin-top: 5px;
      font-weight: 400;
      font-size: 14px;
      line-height: 17px;
      text-decoration-line: underline;
      color: #0f8277;
    }
  }

  .popup-1 {
    bottom: -27px;
    left: 85px;

    img {
      width: 57px;
      height: 57px;
    }
  }

  .popup-2 {
    top: 256px;
    right: -69px;

    img {
      width: 57px;
      height: 57px;
    }
  }
}

.circle-1 {
  width: 60px;
  height: 60px;
  top: 121px;
  left: calc(50% - 742px);
}

.circle-2 {
  width: 64px;
  height: 64px;
  top: 559px;
  left: calc(50% - 653px);
}

.circle-3 {
  width: 41px;
  height: 41px;
  top: 629px;
  left: calc(50% - 694px);
}

.circle-4 {
  width: 23px;
  height: 23px;
  top: 689px;
  left: calc(50% - 653px);
}

.circle-5 {
  width: 30px;
  height: 30px;
  top: 33px;
  left: calc(50% - 18px);
}

.circle-6 {
  width: 48px;
  height: 48px;
  top: 58px;
  left: calc(50% + 120px);
}

.circle-7 {
  width: 114px;
  height: 114px;
  top: -41px;
  left: calc(50% + 626px);
}

.circle-8 {
  width: 23px;
  height: 23px;
  top: 98px;
  left: calc(50% + 624px);
}

.circle-9 {
  width: 57px;
  height: 57px;
  top: 658px;
  left: calc(50% + 648px);
}

@media only screen and (max-width: 1440px) {
  .circle-1 {
    left: -22px;
  }

  .circle-2 {
    top: auto;
    bottom: 144px;
    left: 67px;
  }

  .circle-3 {
    top: auto;
    bottom: 97px;
    left: 26px;
  }

  .circle-4 {
    top: auto;
    bottom: 55px;
    left: 67px;
  }

  .circle-7 {
    top: -41px;
    left: auto;
    right: -20px;
  }

  .circle-8 {
    top: 98px;
    left: auto;
    right: 73px;
  }

  .circle-9 {
    top: auto;
    bottom: 59px;
    left: auto;
    right: 15px;
  }
}

@media only screen and (max-width: 960px) {
  .picture-content {
    .popup-image {
      display: none;
    }
  }
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .main-content {
    padding-left: 30px;
  }
}

@media only screen and (max-width: 699px) {
  .section-01 {
    padding: 145px 0 37px;
  }

  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
    display: block;
  }

  .main-content {
    padding: 0;
    min-width: 10px;
    width: 100%;

    .content-title {
      font-size: 30px;
      line-height: 143.3333333333%;
    }

    .description {
      font-size: 16px;
      line-height: 162.5%;
      margin-top: 26px;
    }

    .button-wrapper {
      margin-top: 35px;
    }
  }

  .picture-content {
    margin-top: 38px;
    margin-right: -30px;
    width: auto;

    .back-image {
      background-size: auto 315px;
      height: 315px;
    }
  }

  .circle-1 {
    top: 111px;
    left: -34px;
  }

  .circle-2 {
    top: 489px;
    left: 7px;

  }

  .circle-3 {
    top: 559px;
    left: -34px;
  }

  .circle-4 {
    top: 619px;
    left: 7px;
  }

  .circle-5 {
    top: 23px;
    left: calc(50% - 3px);
  }

  .circle-6 {
    display: none;
  }

  .circle-7 {
    top: -24px;
    left: auto;
    right: -53px;
  }

  .circle-8 {
    top: 109px;
    left: auto;
    right: 15px;
  }

  .circle-9 {
    top: auto;
    bottom: 15px;
    left: auto;
    right: -23px;
  }
}
</style>