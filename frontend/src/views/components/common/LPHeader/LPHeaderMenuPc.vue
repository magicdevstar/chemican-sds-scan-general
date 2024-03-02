<template>
  <nav class="navigation">
    <ul class="link-list">
        <li class="link">
          <router-link :to="{ name: 'top', hash: '#s03' }">{{
            $t('header.features')
          }}</router-link>
        </li>
        <li class="link">
          <router-link :to="{ name: 'top', hash: '#s05' }">{{
            $t('header.pricing')
          }}</router-link>
        </li>
        <li class="link">
          <router-link :to="{ name: 'corporate' }">{{
            $t('header.company')
          }}</router-link>
        </li>
        <li class="link" v-if="$i18n.locale === 'ja'">
          <router-link to="/login">{{ $t('header.login') }}</router-link>
        </li>
        <!-- 2024/02/17コメントアウト ICCのため -->
        <!-- <li>
          <v-menu class="change-locale-wrap" offset-y>
            <template v-slot:activator="{ on, attrs }">
              <div class="change-locale-btn" v-bind="attrs" v-on="on">
                {{ $t('header.language') }}
                <v-icon right>mdi-chevron-down</v-icon>
              </div>
            </template>
            <v-list style="cursor: pointer">
              <v-list-item>
                <v-list-item-title @click="changeLocale('ja')">{{
                  $t('header.japanese')
                }}</v-list-item-title>
              </v-list-item>
              <v-list-item>
                <v-list-item-title @click="changeLocale('en')">{{
                  $t('header.english')
                }}</v-list-item-title>
              </v-list-item>
            </v-list>
          </v-menu>
        </li> -->
        <li class="link">
          <!-- 日本語の時だけ表示 -->
          <template v-if="$i18n.locale === 'ja'">
            <router-link to="signup" class="button">{{
              $t('header.register')
            }}</router-link>
          </template>
          <!-- その他の言語で表示 -->
          <template v-else>
            <router-link to="/en/contact" class="button">{{
                $t('header.contact')
              }}</router-link>
          </template>
        </li>
      </ul>
  </nav>
</template>

<style lang="scss" scoped>

.navigation { 
  justify-self: right;
  align-self: center;
}

.link-list {
  display: grid;
  grid-auto-flow: column;
  gap: 0 45px;
}

.link {
  align-self: center;
  font-weight: 700;
  font-size: 16px;
  line-height: 143.75%;
}

.link a {
  text-decoration: none;
}

.button {
  padding: 7px 20px 8px;
  height: 35px;
  font-size: 14px;
  line-height: 20px;
}

.change-locale-wrap {
  cursor: pointer;
}
.change-locale-btn {
  color: #057857;
  cursor: pointer;
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .link-list {
    gap: 0 15px;
  }
}

@media only screen and (max-width: 699px) {
  .navigation {
    display: none;
  }
}
</style>