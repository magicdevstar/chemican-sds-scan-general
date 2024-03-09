<template>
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
                      <span class="mb-3 custom-chip custom-red">Digitize all data</span>
                    </div>
                    <span class="font-weight-bold">品質、安全性、スペック等の全情報を デジタル化する</span>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" sm="4">
                <v-card height="120">
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip custom-primary">Manage and distribute wisely</span>
                    </div>

                    <span class="font-weight-bold">全情報を、サプライチェーン全体で適切に管理、共有する</span>
                  </v-card-text>
                </v-card>
              </v-col>
              <v-col cols="12" sm="4">
                <v-card height="120">
                  <v-card-text>
                    <div class="mb-3">
                      <span class="mb-3 custom-chip custom-success">Comply wisely</span>
                    </div>

                    <span class="font-weight-bold">多様化、複雑化する法令や規格を適切に順守する</span>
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
</template>

<style lang="scss" scoped>
.custom-primary-background {
  /* width: 100vw; */
  max-width: 100%;
  background-color: #eef8f6;
}

.custom-chip {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 12px;
  font-weight: bold;
  text-align: left;
  border-radius: 5px;

  &.custom-red {
    border: 1px red solid;
    color: red;
  }

  &.custom-primary {
    border: 1px #0f8277 solid;
    color: #0f8277;
  }

  &.custom-success {
    border: 1px #0073ec solid;
    color: #0073ec;
  }
}
</style>