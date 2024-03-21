<template>
  <div class="section-05">
    <h3 class="section-title">
      Company
    </h3>
    <div class="content-wrapper">
      <ul class="company-overview">
        <li class="company-item">
          <span class="item-title">会社名</span>
          <span class="item-description">株式会社ケミカン (旧 株式会社Good Moneyger)</span>
        </li>
        <li class="company-item">
          <span class="item-title">所在地</span>
          <span class="item-description">〒104-0045 東京都中央区築地3-7-1 TSUKIJI GRANDE 2F</span>
        </li>
        <li class="company-item">
          <span class="item-title">設立</span>
          <span class="item-description">2015年4月</span>
        </li>
        <li class="company-item">
          <span class="item-title">資本金</span>
          <span class="item-description">6,067万円</span>
        </li>
        <li class="company-item">
          <span class="item-title">代表者</span>
          <span class="item-description">代表取締役 清水 俊博</span>
        </li>
        <li class="company-item">
          <span class="item-title">事業内容</span>
          <span class="item-description">製品含有化学物質の調査・管理業務向けSaaS「ケミカン」の開発・提供</span>
        </li>
      </ul>
      <div class="image-wrapper">
        <img class="logo" src="/img/logo.min.svg" alt="ケミカン - SDSを正確にデータ化" />
        <img class="desktop" src="/img/corporate/desktop_image.png" alt="ケミカン - イメージ画像" />
        <img class="start-catapult" src="/img/corporate/F24_STARTPCATAPULT_GOLD.png" alt="ケミカン - STARTPCATAPULT GOLD" />
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.section-05 {
  padding: 80px 0;
  background-color: #eef8f6;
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
}

.content-wrapper {
  max-width: 1024px;
  margin: auto;
  display: flex;
  justify-content: space-between;
}

.company-overview {
  width: 594px;
  flex-shrink: 0;
}

.company-item {
  display: flex;
  padding: 24px 0;
  border-top: 1px solid #e0e0e0;

  &:last-child {
    border-bottom: 1px solid #e0e0e0;
  }
}

.item-title {
  flex-basis: 68px;
  flex-shrink: 0;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 700;
  line-height: normal;
}

.item-description {
  padding-left: 40px;
}

.image-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.logo {
  width: 186px;
}

.desktop {
  width: 331px;
}

.start-catapult {
  width: 261px;
}

@media only screen and (max-width: 930px) {
  .section-05 {
    padding: 48px 0;
  }

  .content-wrapper {
    flex-direction: column;
  }

  .company-overview {
    width: auto;
    margin: 0 32px;
  }

  .company-item {
    padding: 24px 40px;
    align-items: center;
  }

  .item-description {
    padding-left: 32px;
    word-break: break-all;
  }

  .logo {
    padding-top: 24px;
  }

  .start-catapult {
    display: none;
  }
}

@media only screen and (max-width: 699px) {
  .company-overview {
    width: 100%;
    margin: 0;
  }
}
</style>