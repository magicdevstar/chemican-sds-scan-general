<template>
  <main style="overflow-x: hidden">
    <v-container
      class="fill-height custom-background"
      style="height: 760px;
      fluid
    }"
    >
      <v-row justify="center" align="center">
        <v-col cols="12" md="8" lg="10" class="text-container">
          <h2 class="display-2 font-weight-bold mb-3">
            <span class="text-decoration-none">デジタル化で</span>
            <span class="red--text">品質保証に変革</span>を
          </h2>
          <p class="text-h6">
            社内業務フローの見直しからITソフトウェアの実装まで、
            <span class="break-on-lg"
              >クライアントに最適な方法でDXを推進します。</span
            >
          </p>
          <v-btn
            href="https://sdsocr.com/#/"
            target="_blank"
            class="mt-5"
            large
            outlined
            color="primary"
          >
            ケミカンについて詳しく知る
          </v-btn>
        </v-col>
        <v-col cols="12" md="4" lg="2"> </v-col>
      </v-row>
    </v-container>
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
              <v-col
                cols="5"
                sm="4"
                md="2"
                lg="2"
                v-for="member in teamMembers"
                :key="member.name"
                class="mx-md-3"
              >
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
    <div class="custom-primary-background">
      <v-container>
        <v-row>
          <v-col cols="12">
            <div color="teal lighten-5" class="pa-5">
              <h3 class="text-h6 mb-5 text-center font-weight-bold red--text">
                Our Mission
              </h3>
              <h3 class="text-h4 m mb-5 text-center font-weight-bold">
                全ての品質保証業務をデジタル化する
              </h3>
              <v-row justify="center">
                <v-col cols="12" md="8">
                  <p class="text-left">
                    以下を満たすためのプロダクト・コンサルティングサービスを創り、届けます。
                    品質保証の業務効率化を通し、安全で持続可能な社会を実現します。
                  </p>
                </v-col>
              </v-row>
              <v-row class="my-5" justify="center">
                <v-col cols="12" sm="4">
                  <v-card height="120">
                    <v-card-text>
                      <div class="mb-3">
                        <span class="mb-3 custom-chip-red"
                          >Digitize all data</span
                        >
                      </div>
                      <span class="font-weight-bold"
                        >品質、安全性、スペック等の全情報を デジタル化する</span
                      >
                    </v-card-text>
                  </v-card>
                </v-col>
                <v-col cols="12" sm="4">
                  <v-card height="120">
                    <v-card-text>
                      <div class="mb-3">
                        <span class="mb-3 custom-chip-primary"
                          >Manage and distribute wisely</span
                        >
                      </div>

                      <span class="font-weight-bold"
                        >全情報を、サプライチェーン全体で適切に管理、共有する</span
                      >
                    </v-card-text>
                  </v-card>
                </v-col>
                <v-col cols="12" sm="4">
                  <v-card height="120">
                    <v-card-text>
                      <div class="mb-3">
                        <span class="mb-3 custom-chip-success"
                          >Comply wisely</span
                        >
                      </div>

                      <span class="font-weight-bold"
                        >多様化、複雑化する法令や規格を適切に順守する</span
                      >
                    </v-card-text>
                  </v-card>
                </v-col>
              </v-row>
              <v-row justify="center" class="mt-5">
                <v-col cols="12" md="8">
                  <p class="text-left">
                    私たちは、「品質保証業務に関わるソフトウェア」のみならず、
                    「品質保証業務の課題に対する優れた解決策」を提供します。
                  </p>
                </v-col>
              </v-row>
            </div>
          </v-col>
        </v-row>
      </v-container>
    </div>
    <v-container>
      <v-row>
        <v-col cols="12">
          <div color="teal lighten-5" class="pa-5">
            <h3 class="text-h6 mb-5 text-center font-weight-bold red--text">
              News
            </h3>
            <v-row class="my-5" justify="center">
              <v-col cols="12">
                <v-card>
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip-black">コーポレート</span
                      ><span class="ml-3">2023-02-21</span>
                    </div>
                    <span
                      ><a
                        href="https://prtimes.jp/main/html/rd/p/000000037.000024863.html"
                        target="_blank"
                        class="black--text"
                        >「ケミカン」がICC FUKUOKA
                        2024のスタートアップ・カタパルトで優勝しました</a
                      ></span
                    >
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12">
                <v-card>
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip-black">セミナー情報</span
                      ><span class="ml-3">2023-02-06</span>
                    </div>
                    <span
                      ><a
                        href="https://lp.chemican.net/0227seminar-imported-chemicals1"
                        target="_blank"
                        class="black--text"
                        >事例に学ぶ、輸入化学品の管理〜ENEOSマテリアルトレーディング事例紹介〜＜2月27日（火）13:00-14:00
                        オンライン開催予定＞</a
                      ></span
                    >
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12">
                <v-card>
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip-black">コーポレート</span
                      ><span class="ml-3">2023-02-05</span>
                    </div>
                    <span
                      ><a
                        href="https://industry-co-creation.com/news/98564"
                        target="_blank"
                        class="black--text"
                        >日本最大級のビジネス・カンファレンスICC FUKUOKA
                        2024へ弊社代表清水が登壇予定</a
                      ></span
                    >
                  </v-card-text>
                </v-card>
              </v-col>
              <!-- <v-col cols="12">
                <v-card>
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip-black">セミナー情報</span
                      ><span class="ml-3">2023-12-12</span>
                    </div>
                    <span
                      ><a
                        href="https://lp.chemican.net/1212seminar-import0"
                        target="_blank"
                        class="black--text"
                        >安衛法改正でどうなる輸入実務＜12月12日（火）13:00-14:00
                        オンライン開催＞</a
                      ></span
                    >
                  </v-card-text>
                </v-card>
              </v-col> -->
            </v-row>
          </div>
        </v-col>
      </v-row>
    </v-container>
    <div class="custom-primary-background">
      <v-container>
        <v-row>
          <v-col cols="12">
            <div color="teal lighten-5" class="pa-5">
              <h3 class="text-h6 mb-5 text-center font-weight-bold red--text">
                Company
              </h3>
            </div>
          </v-col>
          <v-col cols="12" sm="7">
            <table class="company-table">
              <tbody>
                <tr>
                  <td class="font-weight-bold">会社名</td>
                  <td>株式会社ケミカン (旧 株式会社Good Moneyger)</td>
                </tr>
                <tr>
                  <td class="font-weight-bold">所在地</td>
                  <td>〒104-0045 東京都中央区築地3-7-1 TSUKIJI GRANDE 2F</td>
                </tr>
                <tr>
                  <td class="font-weight-bold">設立</td>
                  <td>2015年4月</td>
                </tr>
                <tr>
                  <td class="font-weight-bold">資本金</td>
                  <td>6,067万円</td>
                </tr>
                <tr>
                  <td class="font-weight-bold">代表者</td>
                  <td>代表取締役 清水 俊博</td>
                </tr>
                <tr>
                  <td class="font-weight-bold">事業内容</td>
                  <td>
                    製品品質情報管理の課題解決・管理業務向けSaaS「ケミカン」の開発・提供
                  </td>
                </tr>
              </tbody>
            </table>
          </v-col>
          <v-col sm="5" class="hidden-sm-and-down">
            <div class="text-center">
              <img
                src="/img/logo.min.svg"
                alt="ケミカン - SDSを正確にデータ化"
                width="45%"
              />
              <br />
              <img
                src="/img/corporate/desktop_image.png"
                alt="ケミカン - イメージ画像"
                width="70%"
              />
              <img
                src="/img/corporate/F24_STARTPCATAPULT_GOLD.png"
                alt="ケミカン - STARTPCATAPULT GOLD"
                width="45%"
              />
            </div>
          </v-col>
        </v-row>
      </v-container>
    </div>
  </main>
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

<style>
.testimonial-wrapper {
  margin-top: 10px;
}
.testimonial-wrapper img {
  height: 25px;
  margin-right: 20px;
  margin-bottom: 10px;
}

.custom-background {
  background-size: auto 100% !important; /* 高さを100%に設定し、幅は自動調整 */
  background-color: #fdfdfd; /* 背景色 */
  background-position: right bottom; /* 画像を右下に配置 */
  background-repeat: no-repeat; /* 画像を繰り返さない */
  background-size: cover; /* 画像をカバーするように調整 */
}
.custom-background {
  /* width: 100vw; */
  max-width: 100%;
}

@media only screen and (min-width: 700px) {
  .custom-background {
    background-image: url("/img/corporate/hero-bg.png");
  }
}
@media only screen and (min-width: 700px) {
  .text-container {
    padding-left: 70px;
  }
}

@media only screen and (min-width: 700px) {
  .break-on-lg::before {
    content: "\A";
    white-space: pre;
  }
}

.avatar-border {
  border: 4px solid;
  border-color: #0f8277;
  border-radius: 50%;
}
.custom-chip-red {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border: 1px red solid;
  color: red;
  border-radius: 5px;
}
.custom-chip-primary {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border: 1px #0f8277 solid;
  color: #0f8277;
  border-radius: 5px;
}
.custom-chip-success {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border: 1px #0073ec solid;
  color: #0073ec;
  border-radius: 5px;
}

.custom-chip-black {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  color: #ffffff;
  background-color: #000000;
  border-radius: 5px;
}

.custom-primary-background {
  /* width: 100vw; */
  max-width: 100%;
  background-color: #eef8f6;
}

.company-table {
  margin-bottom: 100px;
}

.company-table tr {
  padding: 10px 10px;
  height: 70px;
}
.company-table td {
  min-width: 100px;
  padding-left: 30px;
  border-top: 1px solid #e0e0e0;
}

.company-table tr:last-child td {
  border-bottom: 1px solid #e0e0e0;
}

.avatar-border img {
  width: 120px;
  height: 120px;
  object-fit: cover; /* 画像の比率を保ちつつ、指定された領域に収めます */
}
</style>
