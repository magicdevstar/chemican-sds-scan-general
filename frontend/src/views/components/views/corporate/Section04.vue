<template>
  <v-container>
    <v-row>
      <v-col cols="12">
        <div color="teal lighten-5" class="pa-5">
          <h3 class="text-h6 mb-5 text-center font-weight-bold red--text">
            News
          </h3>
          <v-row class="my-5" justify="center">
            <v-col cols="12" v-for="news in newsList" :key="news.title">
              <v-card>
                <v-card-text>
                  <div class="mb-3">
                    <span class="mb-3 custom-chip custom-black">
                      {{ news.category }}
                    </span>
                    <span class="ml-3">
                      {{ news.date }}
                    </span>
                  </div>
                  <span>
                    <a :href="news.url" target="_blank" class="black--text">
                      {{ news.title }}
                    </a>
                  </span>
                </v-card-text>
              </v-card>
            </v-col>
          </v-row>
        </div>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup lang="ts">
const newsList: { title: string, url: string, category: 'セミナー情報' | 'コーポレート', date: string }[] = [
  {
    title: '「ケミカン」がICC FUKUOKA 2024のスタートアップ・カタパルトで優勝しました',
    url: 'https://prtimes.jp/main/html/rd/p/000000037.000024863.html',
    category: 'コーポレート',
    date: '2023-02-21'
  },
  {
    title: '事例に学ぶ、輸入化学品の管理〜ENEOSマテリアルトレーディング事例紹介〜＜2月27日（火）13:00-14:00 オンライン開催予定＞',
    url: 'https://lp.chemican.net/0227seminar-imported-chemicals1',
    category: 'セミナー情報',
    date: '2023-02-06'
  },
  {
    title: '日本最大級のビジネス・カンファレンスICC FUKUOKA 2024へ弊社代表清水が登壇予定',
    url: 'https://industry-co-creation.com/news/98564',
    category: 'コーポレート',
    date: '2023-02-05'
  },
  // {
  //   title: '安衛法改正でどうなる輸入実務＜12月12日（火）13:00-14:00 オンライン開催＞',
  //   url: 'https://lp.chemican.net/1212seminar-import0',
  //   category: 'セミナー情報',
  //   date: '2023-12-12'
  // }
]
</script>

<style lang="scss" scoped>
.custom-chip {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border-radius: 5px;

  &.custom-black {
    color: #ffffff;
    background-color: #000000;
  }
}
</style>