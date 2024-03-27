<template>
  <section class="section-03">
    <h3 class="mission">
      Our Mission
    </h3>
    <h3 class="mission-title">
      全ての品質保証業務をデジタル化する
    </h3>
    <div class="mission-description">
      以下を満たすためのプロダクト・コンサルティングサービスを創り、届けます。
      <br />
      品質保証の業務効率化を通し、安全で持続可能な社会を実現します。
    </div>
    <div class="mission-card-wrapper">
      <div class="mission-card">
        <span class="tag tag-red">Digitize all data</span>
        <p class="card-description">品質、安全性、スペック等の全情報を デジタル化する</p>
      </div>
      <div class="mission-card">
        <span class="tag tag-primary">Manage and distribute wisely</span>
        <p class="card-description">全情報を、サプライチェーン全体で適切に管理、共有する</p>
      </div>
      <div class="mission-card">
        <span class="tag tag-success">Comply wisely</span>
        <p class="card-description">多様化、複雑化する法令や規格を適切に順守する</p>
      </div>
    </div>
    <p class="declaration">
      私たちは、「品質保証業務に関わるソフトウェア」のみならず、
      <br />
      「品質保証業務の課題に対する優れた解決策」を提供します。
    </p>
  </section>
</template>

<style lang="scss" scoped>
.section-03 {
  padding: 80px 0;
  margin: auto;
  background-color: #eef8f6;
}

.mission {
  text-align: center;
  color: var(--red, #EF4444);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;
  /* 22.4px */
}

.mission-title {
  text-align: center;
  padding-top: 24px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 32px;
  font-style: normal;
  font-weight: 700;
  line-height: 140%;
  /* 44.8px */
}

.mission-description {
  text-align: center;
  padding-top: 24px;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 400;
  line-height: 180%;
  /* 28.8px */
}

.mission-card-wrapper {
  padding-top: 32px;
  display: flex;
  justify-content: center;
  gap: 16px;
}

.mission-card {
  width: 330px;
  padding: 24px;
  border-radius: 8px;
  border: 1px solid var(--400-green, #C1D3D2);
  background: var(--general-white, #FFF);
}

.card-description {
  padding-top: 20px;
  margin: 0;
  color: var(--600-chemikan-green---text, #1A3C40);
  font-family: "Noto Sans JP";
  font-size: 16px;
  font-style: normal;
  font-weight: 700;
  line-height: 160%;
  /* 25.6px */
}

.tag {
  padding: 5px 10px;
  margin-bottom: 10px;
  font-size: 14px;
  border-radius: 5px;

  &.tag-red {
    border: 1px #EF4444 solid;
    color: var(--red, #EF4444);
  }

  &.tag-primary {
    border: 1px #0f8277 solid;
    color: #0f8277;
  }

  &.tag-success {
    border: 1px #0073ec solid;
    color: #0073ec;
  }
}

.declaration {
  margin: 0;
  padding-top: 32px;
  text-align: center;
}

@media only screen and (max-width: 699px) {
  .section-03 {
    padding: 49px 32px;
  }

  .mission-title {
    text-align: left;
  }

  .mission-description {
    text-align: left;
  }

  .mission-card-wrapper {
    flex-direction: column;
  }

  .declaration {
    text-align: left;
  }
}
</style>