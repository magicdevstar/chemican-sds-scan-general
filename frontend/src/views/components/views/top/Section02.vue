<template>
  <section class="section-02" id="s02">
    <!-- <div class="background-wrapper">
      <div class="image"></div>
    </div> -->
    <div class="background-image"></div>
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
        <img v-for="testimonialImage in testimonialList" :src="testimonialImage" />
      </div>
      <div class="testimonial-scroller">
        <img v-for="testimonialImage in testimonialList" :src="testimonialImage" />
      </div>
    </div>
    <div class="bg-circle circle-1"></div>
    <div class="bg-circle circle-2"></div>
    <div class="bg-circle circle-3"></div>
    <div class="bg-circle circle-4"></div>
  </section>
</template>

<script lang="ts" setup>
const testimonialList = [
  '/img/top/kao_logo.png',
  '/img/top/emtr_logo.png',
  '/img/top/tok_logo.png',
  '/img/top/mizkan_logo.png',
  '/img/top/suwa_logo.png',
  '/img/top/shinagawa_logo.png',
  '/img/top/kishu_logo.png',
  '/img/top/marubishi_logo.jpg',
]
</script>

<style lang="scss" scoped>
.section-02 {
  background-color: #eef8f6;
  padding: 0;
  width: 100%;
  position: relative;
  overflow: visible;
}

.background-wrapper {
  width: 2581px;
  height: 759px;
  position: absolute;
  top: -100px;
  right: -164px;
  overflow: hidden;

  .image {
    height: 1519px;
    background-color: #fff;
    border-radius: 90%
  }
}

.background-image {
  width: 100%;
  position: absolute;
  top: -100px;
  bottom: 0;
  border-top-right-radius: 80%;
  background: radial-gradient(at 22% 28%, #FFF 50%, #EEF8F6);
}

.content-wrapper {
  max-width: 1440px;
  margin: 0 auto;
  padding: 103px 108px 150px;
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
  z-index: 2;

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
  padding: 32px 0;
  gap: 0 40px;
  display: flex;
  overflow: hidden;
  position: relative;
  background-color: #fff;
  z-index: 1;
}

.testimonial-scroller {
  display: flex;
  gap: 0 40px;
  list-style: none;
  padding: 0;
  animation: infinity-scroll-left 32s infinite linear 0.5s both;
  flex: 1 0 auto;

  img {
    height: 36px;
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

@media only screen and (max-width: 960px) {

  .background-image {
    display: none;
  }

  .content-wrapper {
    padding: 51px 30px 60px;
    background: linear-gradient(148deg, #FFF 37.54%, #EEF8F6 84.95%);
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
}

@media only screen and (max-width: 699px) {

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