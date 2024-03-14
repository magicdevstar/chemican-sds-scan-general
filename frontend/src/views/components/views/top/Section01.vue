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
        <img class="pc-image" src="/img/top/first-visual-pc.min.png" />
        <img class="sp-image" src="/img/top/first-visual-sp.min.png" />
      </div>
    </div>
    <div class="bg-circle circle-1"></div>
    <div class="bg-circle-line circle-line-1"></div>
    <div class="bg-circle circle-2"></div>
    <div class="bg-circle circle-3"></div>
    <div class="bg-circle circle-4"></div>
    <div class="bg-circle circle-5"></div>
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
  min-width: 434px;
  text-align: left;
  position: relative;
  margin: 60px 0 60px 108px;
  justify-self: right;

  .content-title {
    font-weight: 700;
    font-size: 48px;
    line-height: 140%;
  }

  .description {
    margin-top: 16px;
    font-weight: 400;
    font-size: 16px;
    line-height: 143.75%;
  }

  .button-wrapper {
    margin-top: 40px;
    display: flex;
    gap: 0 16px;
    padding-left: 0px !important;
  }
}

.picture-content {
  width: 100%;
  position: relative;
  overflow: visible;

  .pc-image {
    width: 920px;
    margin-left: -130px;
    margin-top: -120px;
  }

  .sp-image {
    display: none;
  }
}

.circle-1 {
  width: 60px;
  height: 60px;
  top: 121px;
  left: calc(50% - 742px);
}

.circle-line-1 {
  width: 29px;
  height: 29px;
  top: 183px;
  left: calc(50% - 693px);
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
  display: none;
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
  .section-01 {
    padding: 145px 36px 37px;
  }

  .content-wrapper {
    display: block;
  }

  .main-content {
    padding: 0;
    width: 100%;
  }

  .content-title {
    font-size: 30px;
    line-height: normal;
  }

  .picture-content {
    .pc-image {
      display: none;
    }

    .sp-image {
      display: inline;
    }
  }
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .main-content {
    padding-left: 30px;
  }
}

@media only screen and (max-width: 699px) {

  .main-content {
    margin: 0;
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
      justify-content: center;
      margin-top: 35px;

      .button {
        padding-left: 16px;
        padding-right: 16px;
      }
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
    display: block;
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