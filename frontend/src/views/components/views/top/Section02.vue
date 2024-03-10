<template>
  <section class="section-02" id="s02">
    <div class="content-wrapper">
      <h2 class="content-title">
        {{ $t('top.chemicalManagement') }}
      </h2>
      <p class="content-description">
        {{ $t('top.sdsManagement1') }}
        <br />
        {{ $t('top.sdsManagement2') }}
        <br />
        {{ $t('top.sdsManagement3') }}
        <br />
        {{ $t('top.sdsManagement4') }}
      </p>
      <div class="image-wrapper">
        <img src="/img/top/beginning_01.min.png" alt="" width="513" height="513" />
      </div>
      <h2 class="content-title title-2">
        {{ $t('top.accurateDataization') }}
      </h2>
      <p class="content-description">
        {{ $t('top.dataizationDescription1') }}
        <br />
        {{ $t('top.dataizationDescription2') }}
        <br />
        {{ $t('top.dataizationDescription3') }}
      </p>
    </div>
    <div class="testimonial-wrapper">
      <div class="testimonial-scroller">
        <img src="/img/top/kao_logo.png" />
        <img src="/img/top/tok_logo.png" />
        <img src="/img/top/emtr_logo.png" />
        <img src="/img/top/suwa_logo.png" />
        <img src="/img/top/shinagawa_logo.png" />
        <img src="/img/top/kishu_logo.png" />
      </div>
      <div class="testimonial-scroller">
        <img src="/img/top/kao_logo.png" />
        <img src="/img/top/tok_logo.png" />
        <img src="/img/top/emtr_logo.png" />
        <img src="/img/top/suwa_logo.png" />
        <img src="/img/top/shinagawa_logo.png" />
        <img src="/img/top/kishu_logo.png" />
      </div>
    </div>
    <div class="bg-circle circle-1"></div>
    <div class="bg-circle circle-2"></div>
    <div class="bg-circle circle-3"></div>
    <div class="bg-circle circle-4"></div>
  </section>
</template>

<style lang="scss" scoped>
.section-02 {
  padding: 0;
  width: 100%;
  position: relative;
  overflow: visible;
}

.content-wrapper {
  margin: 0 auto;
  padding: 103px 108px 150px;
  max-width: 1440px;
  text-align: left;
  position: relative;
  overflow: visible;
}

.content-title {
  font-weight: 700;
  font-size: 30px;
  line-height: 143.3333333333%;
}

.title-2 {
  margin-top: 76px;
}

.content-description {
  margin-top: 26px;
  font-weight: 400;
  font-size: 16px;
  line-height: 143.75%;
}

.image-wrapper {
  display: block;
  position: absolute;
  top: 67px;
  left: 826px;
  z-index: 1;

  img {
    max-width: none;
    width: 513px;
    height: 513px;
  }
}

@keyframes infinity-scroll-left {
  from {
    transform: translateX(0);
  }

  to {
    transform: translateX(-100%);
  }
}

.testimonial-wrapper {
  width: 100%;
  padding: 48px;
  gap: 0 40px;
  display: flex;
  overflow: hidden;
}

.testimonial-scroller {
  display: flex;
  gap: 0 40px;
  list-style: none;
  padding: 0;
  animation: infinity-scroll-left 32s infinite linear 0.5s both;
  flex: 1 0 auto;

  img {
    height: 44px;
  }
}

.circle-1 {
  width: 241px;
  height: 241px;
  top: 260px;
  left: calc(50% + 547px);
}

.circle-2 {
  width: 86px;
  height: 86px;
  top: 527px;
  left: calc(50% + 571px);
}

.circle-3 {
  width: 40px;
  height: 40px;
  top: 695px;
  right: -19px;
  display: none;
}

.circle-4 {
  width: 30px;
  height: 30px;
  top: 27px;
  left: -11px;
  display: none;
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
  }

  .image-wrapper {
    left: 626px;
  }
}

@media only screen and (max-width: 699px) {
  .content-wrapper {
    padding: 51px 30px 60px;
  }

  .content-title {
    font-size: 20px;
    line-height: 145%;
  }

  .title-2 {
    margin-top: 40px;
  }

  .content-description {
    margin-top: 23px;
    font-size: 16px;
    line-height: 162.5%;
  }

  .image-wrapper {
    margin-top: 40px;
    position: relative;
    top: auto;
    left: auto;

    img {
      width: auto;
      height: auto;
      max-width: 100%;
    }
  }

  .circle-1 {
    top: 355px;
    left: auto;
    right: -117px;
  }

  .circle-2 {
    top: 611px;
    left: auto;
    right: 18px;
  }

  .circle-3 {
    display: block;
  }

  .circle-4 {
    display: block;
  }
}
</style>