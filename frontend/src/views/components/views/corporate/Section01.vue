<template>
  <section class="section-01">
    <div class="content-wrapper">
      <h2 class="content-title">
        デジタル化で
        <br />
        <span class="red-title">品質保証に変革</span>を
      </h2>
      <p class="content-description">
        社内業務フローの見直しからITソフトウェアの実装まで、
        <br class="break-point" />
        クライアントに最適な方法でDXを推進します。
      </p>
      <a href="https://sdsocr.com/#/" target="_blank" class="button button_line link-button" large outlined
        color="primary">
        ケミカンについて詳しく知る
      </a>
    </div>
  </section>
</template>

<style lang="scss" scoped>
.section-01 {
  padding: 61px 90px 108px;
  display: flex;
  flex-wrap: wrap;
}

.content-wrapper {
  font-family: "Noto Sans JP";
  color: #1A3C40;
}

.content-title {
  font-size: 48px;
  font-weight: 700;
  line-height: 140%;

  .red-title {
    color: #EF4444;
  }
}

.content-description {
  margin: 16px 0 0;
  font-size: 16px;
  line-height: 160%;
}

.break-point {
  display: none;
}

.link-button {
  margin-top: 40px;
  display: inline-block;
  background-color: #fff;
  padding: 12px 20px;
}

@media only screen and (max-width: 699px) {
  .section-01 {
    padding: 32px 32px 123px;
  }

  .content-title {
    font-size: 32px;
  }

  .break-point {
    display: block;
  }
}


@media only screen and (min-width: 700px) {
  .break-on-lg::before {
    content: "\A";
    white-space: pre;
  }
}
</style>