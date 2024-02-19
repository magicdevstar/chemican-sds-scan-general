<template>
  <footer class="footer" :class="{ 'not-top': isNotTop }">
    <div class="footer--wrap">
      <div class="footer--main">
        <div class="footer--about">
          <router-link to="/" class="footer--logo"
            ><template v-if="$i18n.locale === 'ja'"
              ><img
                src="/img/top/logo_white.min.svg"
                alt="ケミカン - SDSを正確にデータ化"
                width="177"
                height="52"
            /></template>
            <template v-else
              ><img
                src="/img/top/logo_white.en.png"
                alt="Chemical - Accurate SDS Data"
                width="177"
                height="52"
              />
            </template>
          </router-link>
          <p class="footer--about--read">{{ $t('footer.aboutChemican') }}</p>
        </div>

        <div class="footer--navi">
          <ul>
            <li>
              <router-link to="/">{{ $t('footer.about') }}</router-link>
            </li>
            <li>
              <router-link :to="{ name: 'top', hash: '#s03' }">{{
                $t('footer.features')
              }}</router-link>
            </li>
            <li>
              <router-link :to="{ name: 'top', hash: '#s05' }">{{
                $t('footer.pricing')
              }}</router-link>
            </li>
          </ul>
          <ul v-if="$i18n.locale === 'ja'">
            <li v-if="$i18n.locale === 'ja'">
              <router-link to="/signup">{{
                $t('footer.freeTrial')
              }}</router-link>
            </li>
            <li v-if="$i18n.locale === 'ja'">
              <router-link to="/inquiry">{{
                $t('footer.downloadMaterials')
              }}</router-link>
            </li>
            <!-- 日本語の時だけ表示 -->
            <li v-if="$i18n.locale === 'ja'">
              <router-link to="/login">{{ $t('footer.login') }}</router-link>
            </li>
          </ul>
          <ul>
            <li>
              <router-link :to="{ name: 'corporate' }">{{
                $t('footer.company')
              }}</router-link>
            </li>
            <li v-if="$i18n.locale === 'ja'">
              <a
                href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                target="_blank"
                >{{ $t('footer.contact') }}</a
              >
            </li>
            <!-- <li else>
              <router-link to="/en/contact">{{
                $t('footer.contact')
              }}</router-link>
            </li> -->
          </ul>
        </div>
      </div>

      <p class="footer--copy">{{ $t('footer.copyright') }}</p>
    </div>
    <div class="bg-circle footer--bg1"></div>
  </footer>
</template>

<script>
export default {
  data() {
    return {
      isNotTop: false,
    };
  },
  watch: {
    '$route.path': function (newPath) {
      this.isNotTop = newPath !== '/' && newPath !== '/corporate';
    },
  },
  created() {
    this.isNotTop =
      this.$route.path !== '/' && this.$route.path !== '/corporate';
  },
};
</script>

<style>
.not-top {
  background-color: #fff !important;
}
</style>
