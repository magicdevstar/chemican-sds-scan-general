<template>
  <section class="section-04">
    <h3 class="section-title">
      News
    </h3>
    <div class="news-wrapper">
      <div class="news" v-for="news in newsList" :key="news.title">
        <span class="tag tag-black">
          {{ news.category }}
        </span>
        <span class="news-date">
          {{ news.date }}
        </span>
        <a class="news-link" :href="news.url" target="_blank">
          {{ news.title }}
        </a>
      </div>
      <a class="button button_line news-button" href="" target="_blank">
        お知らせ一覧はこちら
      </a>
    </div>
  </section>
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
.section-04 {
  padding: 80px 32px;
}

.section-title {
  padding-bottom: 32px;
  text-align: center;
  color: var(--red, #EF4444);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;
  /* 22.4px */
}

.news-wrapper {
  max-width: 1024px;
  margin: auto;
}

.news {
  padding: 24px;
  border-radius: 8px;
  border: 1px solid var(--400-green, #C1D3D2);
  background: var(--general-white, #FFF);

  &+.news {
    margin-top: 8px;
  }
}

.news-date {
  padding-left: 20px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 14px;
  font-style: normal;
  font-weight: 400;
  line-height: normal;
}

.news-link {
  display: block;
  margin-top: 20px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 400;
  line-height: 160%;
  /* 25.6px */
  text-decoration-line: underline;
}

.tag {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border-radius: 5px;

  &.tag-black {
    color: #fff;
    background: var(--600-chemikan-green---text, #1A3C40);
  }
}

.news-button {
  margin-top: 8px;
  display: inline-block;
}

@media only screen and (max-width: 699px) {
  .section-04 {
    padding: 49px 32px;
  }

  .section-title {
    padding-top: 24px;
  }
}
</style>