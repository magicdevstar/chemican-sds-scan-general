<template>
  <v-container>
    <v-row>
      <v-col cols="12">
        <div color="teal lighten-5" class="pa-5">
          <h3 class="text-h6 mb-5 text-center font-weight-bold red--text">
            About Us
          </h3>
          <h3 class="text-h4 m mb-5 text-center font-weight-bold">
            株式会社ケミカン
          </h3>
          <v-row justify="center">
            <v-col cols="12" md="8">
              <p class="text-left">
                DXコンサルタント、ソフトウェアデベロッパー、化学品管理コンサルタント等が所属するソフトウェアテクノロジーカンパニーです。<br />業界に精通した知識と最新のIT技術力をベースとして化学品管理の業務改善（=DX）を支援するSaaSソフトウェア「ケミカン」を提供しています。
              </p>
            </v-col>
          </v-row>
          <br />
          <v-row class="my-5" justify="center">
            <v-col cols="5" sm="4" md="2" lg="2" v-for="member in teamMembers" :key="member.name" class="mx-md-3">
              <div class="text-center">
                <v-avatar size="120px" class="mb-3 avatar-border">
                  <img :src="member.photo" :alt="member.name" />
                </v-avatar>
              </div>
              <div class="text-center">
                <h3 class="subtitle-2 font-weight-bold">{{ member.name }}</h3>
                <span class="caption">{{ member.role }}</span>
              </div>
            </v-col>
          </v-row>
          <br />
          <h3 class="mt-5 text-h4 mb-4 text-center font-weight-bold">
            "人 × ITで最高のサービスを創る"
          </h3>
          <v-row justify="center" class="mt-5">
            <v-col cols="12" md="8">
              <p class="text-left">
                品質保証は、高度な専門性を必要とし、業務も複雑で、他部署や取引先など多数の関係者との情報連携が必要であったことから、長らく"人が対応するしかない"業務でした。
              </p>
              <p class="text-left">
                私たちは、最新のテクノロジーと人の英知を駆使し、「便利で使いやすいソフトウェア」を開発し、品質保証における非効率でアナログな業務を効率化しています。
              </p>
            </v-col>
          </v-row>
        </div>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
const teamMembers = [
  {
    name: "清水 俊博",
    role: "代表取締役 CEO",
    photo: "/img/corporate/shimizu.png",
  },
  {
    name: "松本 一紀",
    role: "CTO",
    photo: "/img/corporate/matsumoto.png",
  },
  {
    name: "小田 史彦",
    role: "リードエンジニア",
    photo: "/img/corporate/oda.png",
  },
  {
    name: "松崎 洋介",
    role: "エンジニア",
    photo: "/img/corporate/matsuzaki.png",
  },
  {
    name: "栗栖 徳夫",
    role: "エグゼクティブスペシャリスト",
    photo: "/img/corporate/kurisu.png",
  },
];
</script>

<style lang="scss" scoped>
.avatar-border {
  border: 4px solid;
  border-color: #0f8277;
  border-radius: 50%;

  img {
    width: 120px;
    height: 120px;
    object-fit: cover;
    /* 画像の比率を保ちつつ、指定された領域に収めます */
  }
}
</style>