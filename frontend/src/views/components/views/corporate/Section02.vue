<template>
  <section class="section-02">
    <div class="background-wrapper">
      <div class="background-circle"></div>
    </div>
    <div class="content-wrapper">
      <h3 class="about-title">
        About Us
      </h3>
      <h3 class="company-title">
        株式会社ケミカン
      </h3>
      <p class="company-description">
        DXコンサルタント、ソフトウェアデベロッパー、化学品管理コンサルタント等が所属するソフトウェアテクノロジーカンパニーです。
        <br />
        業界に精通した知識と最新のIT技術力をベースとして化学品管理の業務改善（=DX）を支援するSaaSソフトウェア「ケミカン」を提供しています。
      </p>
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
      <div class="mission-wrapper">
        <h3 class="mission-title">
          ”
          <br />
          人 × ITで最高のサービスを創る
          <br />
          ”
        </h3>
        <div class="mission-description">
          品質保証は、高度な専門性を必要とし、業務も複雑で、他部署や取引先など多数の関係者との情報連携が必要であったことから、長らく"人が対応するしかない"業務でした。
          <br />
          <br />
          私たちは、最新のテクノロジーと人の英知を駆使し、「便利で使いやすいソフトウェア」を開発し、品質保証における非効率でアナログな業務を効率化しています。
        </div>
      </div>
    </div>
  </section>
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
.section-02 {
  max-width: 990px;
  margin: auto;
  position: relative;
}

.background-wrapper {
  width: 2680px;
  position: absolute;
  height: 711px;
  overflow: hidden;
  left: calc(50% - 1340px);

  .background-circle {
    height: 1422px;
    border-radius: 50%;
    background-image: linear-gradient(0deg, #FFF 0%, rgba(238, 248, 246, 0.85) 200%);
  }
}

.content-wrapper {
  position: relative;
  padding: 48px 32px;
}

.about-title {
  padding-top: 48px;
  text-align: center;
  color: var(--red, #EF4444);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;
}

.company-title {
  padding-top: 24px;
  text-align: center;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 32px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;
  /* 44.8px */
}

.company-description {
  padding-top: 31px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 400;
  line-height: 180%;
  /* 28.8px */
}

.member-wrapper {
  display: grid;
}

.avatar-border {
  width: 120px;
  border: 4px solid;
  border-color: #0f8277;
  border-radius: 50%;

  img {
    height: 120px;
    object-fit: cover;
    /* 画像の比率を保ちつつ、指定された領域に収めます */
  }
}

.mission-wrapper {
  padding-top: 40px;
}

.mission-title {
  color: var(--600-chemikan-green---text, #1A3C40);
  text-align: center;
  font-family: "Noto Sans JP";
  font-size: 32px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;

  br {
    display: none;
  }
}

.mission-description {
  padding-top: 24px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 400;
  line-height: 160%;
  /* 25.6px */
}

@media only screen and (max-width: 699px) {
  .section-02 {
    &::before {
      width: 1150px;
      height: 610px;
      left: calc(50% - 575px);
    }
  }

  .background-wrapper {
    width: 1150px;
    height: 310px;
    left: calc(50% - 575px);

    .background-circle {
      height: 610px;
      border-radius: 50%;
    }
  }

  .content-wrapper {
    padding: 0 32px 48px;
  }

  .mission-wrapper {
    padding-top: 40px;
  }

  .mission-title {
    text-align: center;

    br {
      display: block;
    }
  }
}
</style>