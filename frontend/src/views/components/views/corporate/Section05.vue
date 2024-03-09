<template>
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
            <img src="/img/logo.min.svg" alt="ケミカン - SDSを正確にデータ化" width="45%" />
            <br />
            <img src="/img/corporate/desktop_image.png" alt="ケミカン - イメージ画像" width="70%" />
            <img src="/img/corporate/F24_STARTPCATAPULT_GOLD.png" alt="ケミカン - STARTPCATAPULT GOLD" width="45%" />
          </div>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>

<style lang="scss" scoped>
.custom-primary-background {
  /* width: 100vw; */
  max-width: 100%;
  background-color: #eef8f6;
}

.company-table {
  margin-bottom: 100px;

  tr {
    padding: 10px 10px;
    height: 70px;
  }

  td {
    min-width: 100px;
    padding-left: 30px;
    border-top: 1px solid #e0e0e0;
  }

  tr:last-child td {
    border-bottom: 1px solid #e0e0e0;
  }
}
</style>