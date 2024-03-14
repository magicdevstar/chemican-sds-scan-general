<template>
  <section class="section-03" id="s03">
    <div class="content-wrapper">
      <h2 class="content-title">{{ $t('top.sdsDataization') }}</h2>
      <p class="content-description">{{ $t('top.languageSupport') }}</p>

      <!-- 各章のデータ化に関する内容 -->
      <ul class="chapter-list">
        <li class="chapter" v-for="chapter in chapters" :key="chapter.id">
          <h3 :class="['chapter-title-wrapper', $i18n.locale]">
            <span class="chapter-number">
              {{ chapter.number }}
            </span>
            <span class="chapter-title">
              {{ chapter.title }}
            </span>
          </h3>
          <p class="chapter-description">{{ chapter.description }}</p>
        </li>
      </ul>

      <div class="point-wrapper">
        <div class="point">
          <img class="point-image" src="/img/top/icon_search.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.convenientSearch') }}</h3>
            <p class="point-description">
              {{ $t('top.searchDescription1') }}
              <br />{{ $t('top.searchDescription2') }}
            </p>
          </div>
        </div>

        <div class="point">
          <img class="point-image" src="/img/top/icon_download.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.batchDownload') }}</h3>
            <p class="point-description">
              {{ $t('top.batchDownloadDescription1') }}
              <br />
              <a href="/files/sample.xlsx" target="_blank">
                {{ $t('top.batchDownloadDescription2') }}
              </a>
            </p>
          </div>
        </div>
      </div>
      <div class="point-wrapper">
        <div class="point">
          <img class="point-image" src="/img/top/icon_write.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.manualEditing') }}</h3>
            <p class="point-description">
              {{ $t('top.manualEditingDescription1') }}
              <br />
              {{ $t('top.manualEditingDescription2') }}
            </p>
          </div>
        </div>

        <div class="point">
          <img class="point-image" src="/img/top/icon_lock.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.securityMeasures') }}</h3>
            <p class="point-description">
              {{ $t('top.securityMeasuresDescription1') }}
              <br />
              {{ $t('top.securityMeasuresDescription2') }}
            </p>
          </div>
        </div>
      </div>
      <div class="point-wrapper">
        <div class="point">
          <img class="point-image" src="/img/top/icon_attention.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.legalCheck') }}</h3>
            <p class="point-description">
              {{ $t('top.legalCheckDescription1') }}
            </p>
          </div>
        </div>

        <div class="point">
          <img class="point-image" src="/img/top/icon_clock.min.png" alt="" width="57" height="57" />
          <div class="point-content">
            <h3 class="point-title">{{ $t('top.sdsUpdateAlert') }}</h3>
            <p class="point-description">
              {{ $t('top.sdsUpdateAlertDescription1') }}
              <br />
              {{ $t('top.sdsUpdateAlertDescription2') }}
            </p>
          </div>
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
  </section>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { i18n } from '@/plugins/vue-i18n';

const chapters = ref(i18n.t('top.chapters') as unknown as { id: string, number: string, title: string, description: string }[]);
</script>

<style lang="scss" scoped>
.section-03 {
  background-color: #eef8f6;
  padding: 72px 0 60px;
  width: 100%;
  position: relative;
  overflow: visible;
}

.content-wrapper {
  margin: 0 auto;
  position: relative;
  overflow: visible;
  z-index: 1;
}

.content-title {
  font-weight: 700;
  font-size: 30px;
  line-height: 143.3333333333%;
  text-align: center;
}

.content-description {
  margin-top: 20px;
  font-weight: 400;
  font-size: 16px;
  line-height: 143.75%;
  text-align: center;
  color: #1a3c40;
}

.chapter-list {
  max-width: 1114px;
  width: 100%;
  margin: 70px auto 0;
  padding: 0;
}

.chapter {
  border-style: solid none;
  border-width: 1px;
  border-color: #c1d3d2;
  padding: 20px 20px;
  font-size: 16px;
  line-height: 143.75%;
  text-align: left;
  display: flex;
  align-items: center;

  &:nth-child(odd) {
    background-color: #FFF;
  }
}

.chapter-title-wrapper {
  font-weight: 700;
  color: #1a3c40;
  white-space: nowrap;
  display: -webkit-box;
  display: -ms-flexbox;
  display: flex;
  -webkit-box-align: center;
  -ms-flex-align: center;
  align-items: center;

  &:before {
    content: '';
    background: url(/img/top/icon_check.min.png) no-repeat 0 0;
    background-size: contain;
    margin-right: 25px;
    width: 27px;
    height: 27px;
    display: block;
  }

  &.ja {
    .chapter-number {
      width: 77px;
    }

    .chapter-title {
      width: 224px;
    }
  }

  &.en {
    .chapter-number {
      width: 100px;
    }

    .chapter-title {
      width: 420px;
    }
  }
}

.chapter+.chapter {
  margin-top: 0;
  border-top: none;
}

.chapter-description {
  font-weight: 400;
  color: #5d6f68;
}

.point-wrapper {
  margin: 60px auto 0;
  width: 100%;
  display: flex;
  flex-direction: row;
  gap: 0 37px;
}

.point {
  text-align: left;
  background-color: #fff !important;
  height: 161px;
  padding: 43px 0 39px;
  display: flex;
  flex: 1 0 0;

  &:nth-child(odd) {
    justify-content: right;
    padding-right: 60px;
    border-top-right-radius: 80px;
    border-bottom-right-radius: 80px;

    .point-content {
      width: 400px;
    }
  }

  &:nth-child(even) {
    padding-left: 123px;
    border-top-left-radius: 80px;
    border-bottom-left-radius: 80px;
  }
}

.point-image {
  margin-right: 20px;
  width: 57px;
  height: 57px;
  display: block;
}

.point-title {
  font-weight: 700;
  font-size: 16px;
  line-height: 143.75%;
  color: #1a3c40;
}

.point-description {
  margin-top: 6px;
  font-weight: 400;
  font-size: 16px;
  line-height: 143.75%;
  color: #1a3c40;
}

.circle-1 {
  width: 48px;
  height: 48px;
  top: 53px;
  left: calc(50% - 680px);
}

.circle-2 {
  width: 30px;
  height: 30px;
  top: 116px;
  left: calc(50% - 713px);
}

.circle-3 {
  width: 40px;
  height: 40px;
  bottom: 167px;
  left: calc(50% - 696px);
}

.circle-4 {
  width: 86px;
  height: 86px;
  bottom: 48px;
  left: calc(50% - 744px);
}

.circle-5 {
  width: 40px;
  height: 40px;
  top: -23px;
  left: calc(50% + 663px);
}

.circle-6 {
  width: 23px;
  height: 23px;
  top: 50px;
  left: calc(50% + 657px);
}

.circle-7 {
  width: 40px;
  height: 40px;
  bottom: 61px;
  left: calc(50% + 623px);
}

.circle-8 {
  width: 23px;
  height: 23px;
  bottom: 32px;
  left: calc(50% + 670px);
}

@media only screen and (max-width: 1440px) {
  .circle-1 {
    left: 40px;
  }

  .circle-2 {
    left: 7px;
  }

  .circle-3 {
    left: 24px;
  }

  .circle-4 {
    left: -24px;
  }

  .circle-5 {
    left: auto;
    right: 7px;
  }

  .circle-6 {
    left: auto;
    right: 40px;
  }

  .circle-7 {
    left: auto;
    right: 57px;
  }

  .circle-8 {
    left: auto;
    right: 27px;
  }
}

@media only screen and (max-width: 960px) {
  .section-03 {
    padding-left: 30px;
    padding-right: 30px;
  }

  .point-wrapper {
    margin-top: 39px;
    flex-direction: column;
    gap: 30px 0;
  }

  .point {
    width: 100%;
    height: auto;

    &:nth-child(odd) {
      justify-content: left;
      padding: 30px 20px 34px;
      border-top-right-radius: 0;
      border-bottom-right-radius: 0;

      .point-content {
        width: auto;
      }
    }

    &:nth-child(even) {
      justify-content: left;
      padding: 30px 20px 34px;
      border-top-left-radius: 0;
      border-bottom-left-radius: 0;
    }
  }
}

@media only screen and (max-width: 699px) {
  .section-03 {
    padding: 51px 0 60px;
  }

  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
  }

  .content-title {
    text-align: left;
  }

  .content-description {
    line-height: 162.5%;
    text-align: left;
  }

  .chapter-list {
    margin-top: 33px;
  }

  .chapter {
    padding: 20px 0;
    flex-wrap: wrap;

    &:nth-child(odd) {
      background-color: transparent;
    }
  }

  .chapter-description {
    margin-top: 3px;
    padding-left: 129px;
    width: 100%;
  }

  .circle-1 {
    top: 27px;
    left: auto;
    right: -15px;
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
    display: none;
  }

  .circle-7 {
    display: none;
  }

  .circle-8 {
    display: none;
  }
}
</style>