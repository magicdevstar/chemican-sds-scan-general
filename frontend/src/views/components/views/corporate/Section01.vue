<template>
  <v-container fluid class="fill-height custom-background">
    <v-row justify="center" align="center">
      <v-col cols="12" md="8" lg="10" class="text-container">
        <h2 class="display-2 font-weight-bold mb-3">
          <span class="text-decoration-none">デジタル化で</span>
          <span class="red--text">品質保証に変革</span>を
        </h2>
        <p class="text-h6">
          社内業務フローの見直しからITソフトウェアの実装まで、
          <span class="break-on-lg">クライアントに最適な方法でDXを推進します。</span>
        </p>
        <v-btn href="https://sdsocr.com/#/" target="_blank" class="mt-5" large outlined color="primary">
          ケミカンについて詳しく知る
        </v-btn>
      </v-col>
      <v-col cols="12" md="4" lg="2"> </v-col>
    </v-row>
  </v-container>
</template>

<style lang="scss" scoped>
.custom-background {
  max-width: 100%;
  height: 760px;
  background-size: auto 100% !important;
  /* 高さを100%に設定し、幅は自動調整 */
  background-color: #fdfdfd;
  /* 背景色 */
  background-position: right bottom;
  /* 画像を右下に配置 */
  background-repeat: no-repeat;
  /* 画像を繰り返さない */
  background-size: cover;
  /* 画像をカバーするように調整 */
}

@media only screen and (min-width: 700px) {
  .custom-background {
    background-image: url("/img/corporate/hero-bg.png");
  }
}


@media only screen and (min-width: 700px) {
  .break-on-lg::before {
    content: "\A";
    white-space: pre;
  }
}
</style>