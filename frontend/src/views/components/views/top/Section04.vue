<template>
  <section class="section-04" id="s04">
    <h2 class="content-title">
      {{ $t('top.reasonsToChoose') }}
    </h2>
    <p class="content-description">
      {{ $t('top.dataAccuracy') }}
    </p>
    <div class="content-wrapper">
      <div class="point-wrapper">
        <div class="point point-1">
          <h3 class="point-title">
            {{ $t('top.sdsUpload') }}
          </h3>
          <p class="point-description">
            {{ $t('top.sdsUploadDescription1') }}
            <br />
            {{ $t('top.sdsUploadDescription2') }}
          </p>
        </div>
        <div class="point point-2">
          <h3 class="point-title">
            {{ $t('top.aiOcr') }}
          </h3>
          <p class="point-description">
            {{ $t('top.aiOcrDescription1') }}
            <br />
            {{ $t('top.aiOcrDescription2') }}
          </p>
        </div>
        <div class="point point-3">
          <h3 class="point-title">
            {{ $t('top.manualCheck') }}
          </h3>
          <p class="point-description">
            {{ $t('top.manualCheckDescription1') }}
          </p>
        </div>

      </div>
      <img src="/img/top/wave.svg" class="background-wave" />
    </div>

    <div class="bg-circle circle-1"></div>
    <div class="bg-circle circle-2"></div>
  </section>
</template>

<style lang="scss" scoped>
.section-04 {
  background: linear-gradient(180deg, #FFF -8.35%, #EEF8F6 50.88%, #FFF 117.26%);
  padding: 85px 0 94px;
  width: 100%;
  position: relative;
  overflow: visible;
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

.content-wrapper {
  position: relative;
}

.background-wave {
  width: 100%;
  position: absolute;
  top: 62px;
  left: 0;
  right: 0;
  bottom: 0;
}

.point-wrapper {
  margin: 62px auto 0;
  max-width: 1138px;
  width: 100%;
  position: relative;
  display: flex;
  justify-content: space-between;
  z-index: 1;
}

.point {
  padding: 78px 55px 28px;
  width: 300px;
  height: 300px;
  display: block;
  background-repeat: no-repeat;
  background-position: center center;
  background-size: contain;

  &.point-1 {
    background-image: url(/img/top/choose_point1.min.png);
  }

  &.point-2 {
    background-image: url(/img/top/choose_point2.min.png);
  }

  &.point-3 {
    background-image: url(/img/top/choose_point3.min.png);
  }
}

.point-title {
  font-weight: 700;
  font-size: 20px;
  line-height: 115%;
  text-align: center;
  color: #0f8277;
}

.point-description {
  margin-top: 19px;
  text-align: left;
}

.circle-1 {
  width: 18px;
  height: 18px;
  top: -10px;
  left: calc(50% + 658px);
}

.circle-2 {
  width: 23px;
  height: 23px;
  top: 13px;
  left: 51px;
  display: none;
}

@media only screen and (max-width: 1440px) {
  .circle-1 {
    left: auto;
    right: 44px;
  }
}

@media only screen and (min-width: 700px) and (max-width: 960px) {

  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
  }

  .point {
    padding: 78px 45px 28px;
    max-width: 300px;
    width: 31.5%;
  }
}

@media only screen and (max-width: 890px) {
  .section-04 {
    padding: 52px 37px 39px;
    background: none;
  }

  .background-wave {
    display: none;
  }

  .point-wrapper {
    margin-top: 36px;
    flex-direction: column;
    justify-content: center;
    gap: 30px 0;
  }

  .point {
    margin: 0 auto;
    padding: 78px 45px 28px;
    max-width: 300px;
    width: 100%;
  }
}

@media only screen and (max-width: 699px) {

  .content-title {
    text-align: left;
  }

  .content-description {
    text-align: left;
  }

  .circle-1 {
    width: 41px;
    height: 41px;
    top: -35px;
    left: -11px;
  }

  .circle-2 {
    display: block;
  }
}

@media only screen and (max-width: 320px) {
  .point {
    margin: 0 auto;
    padding: 58px 45px 28px;
    max-width: 260px;
    width: 100%;
    height: 260px;
  }
}
</style>