<template>
  <footer class="footer" :class="{ 'not-top': isNotTop }">
    <div class="content-wrapper">
      <div class="main-content">
        <div class="about-company">
          <router-link to="/" class="logo">
            <template v-if="$i18n.locale.startsWith('ja')">
              <img
                src="/img/top/logo_white.min.svg"
                alt="ケミカン - SDSを正確にデータ化"
                width="177"
                height="52"
              />
            </template>

            <template v-else>
              <img
                src="/img/top/logo_white.en.min.svg"
                alt="Chemical - Accurate SDS Data"
                width="177"
                height="52"
              />
            </template>
          </router-link>
          <p class="description">
            {{ $t(m.aboutChemican1) }}
            <br />
            {{ $t(m.aboutChemican2) }}
          </p>
        </div>
        <div class="link-list">
          <ul class="link-wrapper">
            <li class="link">
              <router-link to="/">
                {{ $t(m.about) }}
              </router-link>
            </li>
            <li class="link">
              <router-link :to="{ name: 'top', hash: '#s03' }">
                {{ $t(sharedMessages.features) }}
              </router-link>
            </li>
            <li class="link">
              <router-link :to="{ name: 'top', hash: '#s05' }">
                {{ $t(m.pricing) }}
              </router-link>
            </li>
          </ul>
          <ul v-if="$i18n.locale.startsWith('ja')" class="link-wrapper">
            <li class="link">
              <router-link to="/signup">
                {{ $t(sharedMessages.freeTrial) }}
              </router-link>
            </li>
            <li class="link">
              <a href="https://support.chemican.com/hc/ja/requests/new">
                {{ $t(m.downloadMaterials) }}
              </a>
            </li>
            <li class="link">
              <router-link to="/login">
                {{ $t(sharedMessages.login) }}
              </router-link>
            </li>
          </ul>
          <ul class="link-wrapper">
            <li class="link">
              <router-link :to="{ name: 'corporate' }">
                {{ $t(sharedMessages.company) }}
              </router-link>
            </li>
            <li v-if="$i18n.locale.startsWith('ja')" class="link">
              <a
                href="https://support.chemican.com/hc/ja/requests/new"
                target="_blank"
              >
                {{ $t(sharedMessages.contactUs) }}
              </a>
            </li>
            <!--
              <li v-else class="link">
                <router-link to="/en/contact">
                  {{$t(sharedMessages.contactUs)}}
                </router-link>
              </li>
            -->
          </ul>
        </div>
      </div>
      <p class="copy-right">{{ $t(m.copyright) }}</p>
    </div>
    <div class="bg-circle circle-1"></div>
  </footer>
</template>

<script setup lang="ts">
import { ref, watch, onMounted, getCurrentInstance } from 'vue';
import { defineMessages } from '@/lib/i18n';
import sharedMessages from '@/lib/shared-messages';

const m = defineMessages({
  aboutChemican1: '化学物質管理の第一歩はSDS管理から、',
  aboutChemican2: 'ケミカンならSDSを正確にデータ化できます',
  about: 'ケミカンとは',
  pricing: '料金',
  downloadMaterials: '資料ダウンロード',
  copyright: 'Chemican, Inc. All Rights Reserved',
  altLogoEn: 'Chemical - Accurate SDS Data',
});

const isNotTop = ref(false);
const { proxy } = getCurrentInstance();

const updateIsNotTop = () => {
  isNotTop.value =
    proxy.$route.path !== '/' && proxy.$route.path !== '/corporate';
};

watch(() => proxy.$route.path, updateIsNotTop);

onMounted(updateIsNotTop);
</script>

<style lang="scss" scoped>
.footer {
  background-color: #eef8f6;
  background-image: url(/img/top/footer.min.png);
  background-position: 0 0;
  background-repeat: no-repeat;
  background-size: 100% auto;
  padding-top: 100px;
  padding-top: max(6.9444444444vw, 100px);
  width: 100%;
  max-width: 100%;
  position: relative;
  display: block;
  overflow: visible;

  &.not-top {
    background-color: #fff !important;
  }
}

.content-wrapper {
  background-color: #0f8277;
  margin: 0 auto;
  padding: 0 67px 30px;
  max-width: 1440px;
  width: 100%;
  text-align: left;
  position: relative;
  overflow: hidden;
  z-index: 1;
}

.main-content {
  display: flex;
  justify-content: space-between;
}

.about-company {
  .logo {
    width: 177px;
    height: 53px;
    display: block;
  }

  .description {
    margin-top: 20px;
    font-weight: 400;
    font-size: 14px;
    line-height: 142.8571428571%;
    color: #fff !important;
  }
}

.link-list {
  max-width: 660px;
  width: calc(100% - 300px);
  white-space: nowrap;
  display: flex;
}

.link-wrapper {
  width: 33.3%;
  display: block;
}

.link {
  font-style: normal;
  font-weight: 400;
  font-size: 16px;
  line-height: 212.5%;
  color: #fff !important;
  display: block;

  a {
    text-decoration: none;
    color: #fff !important;
  }
}

.copy-right {
  margin-top: 117px;
  color: #6aaba5;
}

.circle-1 {
  width: 88px;
  height: 88px;
  top: 10px;
  left: calc(50% + 570px);
}

@media only screen and (max-width: 1440px) {
  .circle-1 {
    top: 10px;
    left: auto;
    right: 62px;
    z-index: 2;
  }
}

@media only screen and (min-width: 700px) and (max-width: 960px) {
  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
  }
}

@media only screen and (max-width: 810px) {
  .content-wrapper {
    padding-left: 30px;
    padding-right: 30px;
  }

  .main-content {
    display: block;
  }

  .link-list {
    margin-top: 38px;
    max-width: 100%;
    width: 100%;
  }

  .copy-right {
    margin-top: 72px;
  }
}

@media only screen and (max-width: 699px) {
  .footer {
    padding-top: 50px;
  }

  .link-list {
    margin-top: 38px;
    width: auto;
    display: block;
  }

  .link-wrapper {
    width: 100%;
    padding-left: 0;
  }

  .link {
    line-height: 275%;
  }

  .copy-right {
    margin-top: 72px;
    text-align: center;
  }

  .circle-1 {
    top: -25px;
    left: auto;
    right: 15px;
    z-index: 2;
  }
}
</style>
