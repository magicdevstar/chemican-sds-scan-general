<template>
  <v-navigation-drawer
    :value="showSdsDetailView"
    fixed
    right
    :width="width"
    permanent
    class="sds-detail-view"
  >
    <v-progress-linear
      v-if="isLoadingSds"
      indeterminate
      color="primary"
      height="10"
    />
    <v-overlay :value="isLoadingSds">
      <div class="text-center text-h4 white--text">
        {{ $t(m.loadingData) }}
      </div>
    </v-overlay>
    <v-toolbar elevation="0">
      <v-btn
        class="drawer-close-button"
        icon
        @click="updatePdf(''), closeSdsDetail()"
      >
        <v-icon>mdi-close</v-icon>
      </v-btn>
      <v-toolbar-title class="content-title">
        <span>{{ name }}</span>
      </v-toolbar-title>
      <v-btn
        class="sds-swich-button"
        icon
        :disabled="!hasPrevSds"
        @click="updatePdf(''), showPrevSds()"
      >
        <v-icon>mdi-chevron-left</v-icon>
      </v-btn>
      <v-btn
        class="sds-swich-button"
        icon
        :disabled="!hasNextSds"
        @click="updatePdf(''), showNextSds()"
      >
        <v-icon>mdi-chevron-right</v-icon>
      </v-btn>
      <div v-if="isEditing" class="action-button-wrapper">
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          outlined
          @click="cancelEdit"
        >
          {{ $t(sharedMessages.cancel) }}
        </v-btn>
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          :disabled="isUploading"
          :loading="isUploading"
          @click="
            resetProductIndex(),
              updatePdf(''),
              updateCompanySds(fileTags, departments),
              endEdit()
          "
          >{{ $t(m.save) }}</v-btn
        >
      </div>
      <div v-else class="action-button-wrapper">
        <v-tooltip bottom>
          <span>{{ tooltipMessage }}</span>
          <template #activator="{ on, attrs }">
            <v-btn
              class="ml-3"
              color="primary"
              outlined
              v-bind="attrs"
              @click="copyText"
              v-on="on"
            >
              <v-icon> mdi-content-copy </v-icon>
            </v-btn>
          </template>
        </v-tooltip>
        <ReAnalysisSds
          :status-id="props.statusId"
          :sds-uuid="uuid"
          :disabled="!hasSdsRequestPermission(departments)"
        />
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          :disabled="!hasSdsEditPermission(departments)"
          @click="startEdit"
        >
          {{ $t(sharedMessages.edit) }}
        </v-btn>
      </div>
    </v-toolbar>
    <v-divider></v-divider>

    <div
      class="main-container d-flex flex-column sds-detail-attach height-auto drawer-content"
    >
      <!-- <div class="d-flex flex-row pdf-size-selector-wrapper"> -->
      <div class="col-12">
        <div
          class="d-flex flex-row align-center text-center pdf-size-selector-wrapper"
        >
          <v-subheader class="text-no-wrap">{{
            $t(sharedMessages.pdfDisplay)
          }}</v-subheader>
          <v-select
            v-model="selectedPdfDisplayDetailViewOption"
            class="custom-form-item overflow-visible pdf-size-selector"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            hide-details
            dense
            outlined
            label=""
          >
          </v-select>
        </div>
      </div>
      <div class="wrap-container d-flex flex-row">
        <div
          :class="{
            'col-12': selectedPdfDisplayDetailViewOption === 'none',
            'col-6': selectedPdfDisplayDetailViewOption === 'default',
            'col-8': selectedPdfDisplayDetailViewOption === 'min',
            'col-4': selectedPdfDisplayDetailViewOption === 'max',
          }"
        >
          <v-tabs fixed-tabs class="sds-tabs">
            <v-tab>{{ $t(m.sdsInfo) }}</v-tab>
            <v-tab>{{ $t(m.checkItems) }}</v-tab>
            <v-tab>{{ $t(m.editHistory) }}</v-tab>
            <v-tab-item class="pa-3 scrollable-tab">
              <div>
                <SdsTableSectionAccordionDefault>
                  <template #content>
                    <SdsTableSectionDefault
                      :uuid="uuid"
                      :name="name"
                      :created-at="createdAt"
                      :last-updated-at="lastUpdatedAt"
                      :upload-user="uploadUser"
                      :assignee-users="assigneeUsers"
                      :company-users="companyUsers"
                      :supplier-confirmed-at="supplierConfirmedAt"
                      :assessed-at="assessedAt"
                      :last-cross-check-ended-at="lastCrossCheckEndedAt"
                      :status-id="statusId"
                      :status-options="statusOptions"
                      :note="note"
                      :product-codes="productCodes"
                      :admin-note="adminNote"
                      :is-editing="isEditing"
                      :product-form-items="productFormItems"
                      :status-list="statusList"
                      :product-index.sync="productIndex"
                      :products="products"
                      :file-tags.sync="fileTags"
                      :attachments="attachments"
                      :departments="departments"
                      :company-departments="companyDepartments"
                      :can-export-create-simple-count="
                        canExportCreateSimpleCount
                      "
                      :can-export-create-simple-count-v3="
                        canExportCreateSimpleCountV3
                      "
                      @update:name="updateName"
                      @update:note="updateNote"
                      @update:attachments="updateAttachments"
                      @update:productCodes="updateProductCodes"
                      @update:assessedAt="updateAssessedAt"
                      @update:productFormItems="updateProductFormItems"
                      @update:fileTags="updateFileTags"
                      @update:assigneeUsers="updateAssigneeUsers"
                      @update:departments="updateFileDepartments"
                      @exportCreateSimple="exportCreateSimple"
                      @exportCreateSimpleV3="exportCreateSimpleV3"
                      @update:isUploading="isUploading = $event"
                    />
                  </template>
                </SdsTableSectionAccordionDefault>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title> {{ $t(m.basicInfo) }} </template>
                  <template #content>
                    <SdsTableSection0
                      :created-at="createdAt"
                      :published-at="publishedAt"
                      :revised-at="revisedAt"
                      :status-id="statusId"
                      :note="note"
                      :admin-note="adminNote"
                      :is-editing="isEditing && canEdit"
                      :product-form-items="productFormItems"
                      :status-list="statusList"
                      :product-index.sync="productIndex"
                      :products="products"
                      @update:publishedAt="updatePublishedAt"
                      @update:revisedAt="updateRevisedAt"
                      @update:statusId="updateStatusId"
                      @update:note="updateNote"
                      @update:products="updateProducts"
                      @update:productFormItems="updateProductFormItems"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.chemicalAndCompanyInfoManufacturer) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection1Manufacturer
                      v-if="products.length"
                      :manufacturers="
                        products[productIndex].sds_section1_manufacturers
                      "
                      :is-editing="isEditing && canEdit"
                      @update:manufacturers="updateSection1Manufacturers"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.chemicalAndCompanyInfoImporter) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection1Importer
                      v-if="products.length"
                      :importers="
                        products[productIndex].sds_section1_importers ?? []
                      "
                      :is-editing="isEditing && canEdit"
                      @update:importers="updateSection1Importers"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.summaryOfHazard) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection2Ghs
                      v-if="products.length"
                      :is-editing="isEditing && canEdit"
                      :sds-section2-list="
                        products[productIndex].sds_section2_list
                      "
                      @update:sdsSection2List="updateSection2"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.ghsLabel) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection2Label
                      v-if="products.length"
                      :is-valid.sync="isValidSection2Label[productIndex]"
                      :sds-section2-label="
                        products[productIndex].sds_section2_label
                      "
                      :is-editing="isEditing && canEdit"
                      @update:sdsSection2Label="updateSection2Label"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.compositionAndInformation) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection3
                      v-if="products.length"
                      :product-index.sync="productIndex"
                      :products="products"
                      :section3="products[productIndex].sds_section3"
                      :is-editing="isEditing && canEdit"
                      @update:section3="updateSection3"
                    />

                    <SdsTableSection3Material
                      v-if="products.length"
                      :product-index.sync="productIndex"
                      :products="products"
                      :section3="products[productIndex].sds_section3"
                      :is-editing="isEditing && canEdit"
                      @update:section3="updateSection3"
                    />
                    <SdsTableSection3Impurity
                      v-if="products.length && false"
                      :product-index.sync="productIndex"
                      :products="products"
                      :section3="products[productIndex].sds_section3"
                      :is-editing="isEditing && canEdit"
                      @update:section3="updateSection3"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title> {{ $t(m.exposureLimits) }} </template>
                  <template #content>
                    <div class="text-subtitle-1 ml-5">
                      {{ $t(sharedMessages.skinProtection) }}
                    </div>
                    <SdsTableSection8
                      v-for="(section8, index) in sdsSection8List"
                      :key="index"
                      :is-valid.sync="isValidSection8[index]"
                      :section8="section8"
                      :is-editing="isEditing && canEdit"
                      class="mx-5 mb-2"
                      @update:section8="updateSection8($event, index)"
                    />
                    <div class="text-subtitle-1 ml-5">
                      {{ $t(m.acgihOel) }}
                    </div>
                    <SdsTableSection8ACGIH
                      v-if="products.length"
                      :acgihs="currentAcgihs"
                      :products="products"
                      :product-index.sync="productIndex"
                      :is-editing="isEditing && canEdit"
                      class="mx-5 mb-5"
                      @update:acgih="updateSection8ACGIH"
                    />

                    <div class="text-subtitle-1 ml-5">
                      {{ $t(m.jsohOel) }}
                    </div>
                    <SdsTableSection8JSOH
                      v-if="products.length"
                      :jsohs="currentJsohs"
                      :products="products"
                      :is-editing="isEditing && canEdit"
                      class="mx-5 mb-5"
                      @update:jsoh="updateSection8JSOH"
                    />

                    <div class="text-subtitle-1 ml-5">{{ $t(m.dnelDmel) }}</div>
                    <SdsTableSection8DNELDMEL
                      v-if="products.length"
                      :dnel-dmels="currentDnelDmels"
                      :products="products"
                      :is-editing="isEditing && canEdit"
                      class="mx-5 mb-5"
                      @update:dnelDmel="updateSection8DNELDMEL"
                    />
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    <div>{{ $t(m.physicalAndChemicalProperties) }}</div>
                    <v-chip
                      v-if="isEditing && canEdit"
                      label
                      small
                      class="primary body-1 my-1"
                    >
                      {{ $t(m.selectProductToInput) }}
                    </v-chip>
                  </template>
                  <template #content>
                    <SdsTableSection9
                      v-if="products.length"
                      :is-editing="isEditing && canEdit"
                      :product-index.sync="productIndex"
                      :products="products"
                      :section9="products[productIndex].sds_section9_list"
                      @update:section9="updateSection9"
                    />
                    <SdsTableSection9BoilingPoint
                      v-if="products.length"
                      :boiling-point-list="
                        products[productIndex].sds_section9_boiling_point_list
                      "
                      :is-editing="isEditing && canEdit"
                      :is-valid.sync="isValidSection9NewBoilingPoint"
                      @update:boilingPointList="updateSection9BoilingPoint"
                    />

                    <SdsTableSection9FlashPoint
                      v-if="products.length"
                      :flash-point-list="
                        products[productIndex].sds_section9_flash_point_list
                      "
                      :is-editing="isEditing && canEdit"
                      :is-valid.sync="isValidSection9NewFlashPoint"
                      @update:flashPointList="updateSection9FlashPoint"
                    />
                  </template>
                </SdsTableSectionAccordion>

                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title>
                    {{ $t(m.transportationPrecautions) }}
                  </template>
                  <template #content>
                    <SdsTableSection14
                      :is-valid.sync="isValidSection14"
                      :is-editing="isEditing && canEdit"
                      :un-number="unNumber"
                      @update:unNumber="updateUnNumber"
                    />
                  </template>
                </SdsTableSectionAccordion>

                <SdsTableSectionAccordion :is-show="canEdit">
                  <template #title> {{ $t(m.applicableLaws) }} </template>
                  <template #content>
                    <!-- Section15 -->
                    <div elevation="0" class="mx-auto mb-5 ml-5">
                      <SdsTableSection15
                        v-if="products.length"
                        :product-index.sync="productIndex"
                        :products="products"
                        :section15="section15WithoutMaterialList"
                        :is-editing="isEditing && canEdit"
                        @update:section15="updateSection15WithoutMaterialList"
                      />
                    </div>
                  </template>
                </SdsTableSectionAccordion>
                <SdsTableSectionAccordion v-if="false" :is-show="canEdit">
                  <template #title>
                    {{ $t(m.applicableLawsPerMaterial) }}
                  </template>
                  <template #content>
                    <div elevation="0" class="mx-auto mb-5 ml-5">
                      <SdsTableSection15Material
                        v-if="products.length"
                        :product-index.sync="productIndex"
                        :products="products"
                        :section15="section15WithMaterialList"
                        :is-editing="isEditing && canEdit"
                        :sds-id="activeSds.uuid"
                        :section3-material-list="[
                          ...(products[productIndex].sds_section3
                            .material_list ?? []),
                          ...(products[productIndex].sds_section3
                            .impurity_list ?? []),
                        ]"
                        @update:section15="updateSection15WithMaterialList"
                      />
                    </div>
                  </template>
                </SdsTableSectionAccordion>
              </div>
            </v-tab-item>
            <v-tab-item class="pa-3 scrollable-tab">
              <SdsTableSectionAccordion :is-show="true">
                <template #title>{{ $t(m.versionInfo) }}</template>
                <template #content>
                  <div class="pb-5 px-5 body-2">
                    <ul class="pa-0">
                      <li class="body-2">
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.product_names.title }}
                        </div>
                        <div class="pb-5">
                          <div v-if="!checkProps.product_names.value.length">
                            -
                          </div>
                          <v-chip
                            v-for="(item, itemIndex) in checkProps.product_names
                              .value"
                            :key="itemIndex"
                            class="mt-1 mr-1"
                          >
                            {{ item }}
                          </v-chip>
                        </div>
                        <v-divider />
                      </li>
                      <li class="body-2">
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.manufacturer_names.title }}
                        </div>
                        <div class="pb-5">
                          <div
                            v-if="!checkProps.manufacturer_names.value.length"
                          >
                            -
                          </div>
                          <v-chip
                            v-for="(item, itemIndex) in checkProps
                              .manufacturer_names.value || []"
                            :key="itemIndex"
                            class="mt-1 mr-1"
                          >
                            {{ item }}
                          </v-chip>
                        </div>
                        <v-divider />
                      </li>
                      <li>
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.revision_date.title }}
                        </div>
                        <div class="pb-5">
                          <div>
                            {{ checkProps.revision_date.value || ' - ' }}
                          </div>
                        </div>
                        <v-divider />
                      </li>
                      <li class="body-2">
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.supplier_confirmed_at.title }}
                        </div>
                        <div class="pb-5">
                          <div v-if="!isEditing">
                            {{
                              supplierConfirmedAt
                                ? formatToDate(supplierConfirmedAt)
                                : '-'
                            }}
                          </div>
                          <div v-else>
                            <v-dialog
                              ref="dialog"
                              v-model="modalSupplierConfirmedAt"
                              :label="$t(sharedMessages.supplierConfirmedAt)"
                              width="290px"
                            >
                              <template #activator="{ on, attrs }">
                                <v-text-field
                                  :value="
                                    supplierConfirmedAt
                                      ? formatToDate(supplierConfirmedAt)
                                      : ''
                                  "
                                  :label="
                                    $t(sharedMessages.supplierConfirmedAt)
                                  "
                                  prepend-icon="mdi-calendar"
                                  hide-details="auto"
                                  readonly
                                  clearable
                                  v-bind="attrs"
                                  @click:clear="updateSupplierConfirmedAt(null)"
                                  v-on="on"
                                ></v-text-field>
                              </template>
                              <v-date-picker
                                :value="supplierConfirmedAt"
                                locale="ja"
                                scrollable
                                @input="updateSupplierConfirmedAt"
                              >
                                <v-spacer></v-spacer>
                                <v-btn
                                  text
                                  color="primary"
                                  @click="closeSupplierConfirmedAtModal"
                                  >{{ $t(sharedMessages.ok) }}</v-btn
                                >
                              </v-date-picker>
                            </v-dialog>
                          </div>
                        </div>
                        <v-divider />
                      </li>
                      <li class="body-2">
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.revision_status.title }}
                        </div>
                        <div class="pb-5">
                          <div v-if="checkProps.revision_status.value">
                            <v-chip
                              v-if="checkProps.revision_status.value.showChip"
                              small
                              :color="checkProps.revision_status.value.fill"
                              outlined
                              class="mt-2"
                            >
                              {{ $t(checkProps.revision_status.value.text) }}
                            </v-chip>
                            <div
                              v-if="
                                checkProps.revision_status.value.description
                              "
                              :class="
                                checkProps.revision_status.value
                                  .descriptionClass
                              "
                              class="mt-1"
                            >
                              {{
                                $t(
                                  checkProps.revision_status.value.description,
                                  {
                                    revised_at: formatToDate(
                                      activeSds.revised_at
                                    ),
                                    supplier_confirmed_at: formatToDate(
                                      activeSds.supplier_confirmed_at
                                    ),
                                    sds_expiration_years:
                                      company.sds_expiration_years,
                                  }
                                )
                              }}
                              <v-tooltip
                                v-if="checkProps.revision_status.value.tooltip"
                                top
                                color="primary"
                                max-width="338"
                              >
                                <span>{{
                                  $t(checkProps.revision_status.value.tooltip)
                                }}</span>
                                <template #activator="{ on, attrs }">
                                  <v-icon
                                    small
                                    :color="
                                      checkProps.revision_status.value.fill
                                    "
                                    v-bind="attrs"
                                    v-on="on"
                                  >
                                    help
                                  </v-icon>
                                </template>
                                <div>
                                  {{ $t(checkProps.revision_status.tooltip) }}
                                </div>
                              </v-tooltip>
                            </div>
                          </div>
                          <div v-else>-</div>
                        </div>
                        <v-divider />
                      </li>
                      <li>
                        <div class="font-weight-bold pt-5">
                          {{ checkProps.update_infos.title }}
                        </div>
                        <div class="pb-5">
                          <v-simple-table
                            v-if="checkProps.update_infos.value?.length"
                            dense
                            class="mt-2"
                          >
                            <thead>
                              <tr>
                                <th class="px-2 text-left font-weight-bold">
                                  {{ $t(sharedMessages.sdsName) }}
                                </th>
                                <th />
                                <th class="px-2 text-left font-weight-bold">
                                  {{ $t(m.revisionDate) }}
                                </th>
                                <th />
                              </tr>
                            </thead>
                            <tbody>
                              <tr
                                v-for="(update, updateIndex) in checkProps
                                  .update_infos.value"
                                :key="updateIndex"
                              >
                                <td class="px-2">{{ update.name }}</td>
                                <td class="px-2">
                                  <v-chip
                                    v-if="update.isLatest"
                                    label
                                    x-small
                                    color="error"
                                    outlined
                                  >
                                    {{ $t(m.latest) }}
                                  </v-chip>
                                </td>
                                <td class="px-2" style="min-width: 125px">
                                  {{ update.revised_at }}
                                </td>
                                <td class="px-2">
                                  <a :href="update.url" target="_blank">
                                    <v-icon>mdi-open-in-new</v-icon>
                                  </a>
                                </td>
                              </tr>
                            </tbody>
                          </v-simple-table>
                        </div>
                      </li>
                    </ul>
                    <div v-if="checkProps.alerts.length" class="body-2">
                      <div
                        v-for="(alert, index) in checkProps.alerts"
                        :key="index"
                        class="d-flex flex-row"
                      >
                        <v-icon small color="error">mdi-alert-outline</v-icon>
                        <div class="flex-grow-1 mx-1">{{ alert.text }}</div>
                        <div>
                          <a href="">{{ $t(m.viewDetails) }}</a>
                        </div>
                      </div>
                    </div>
                  </div>
                </template>
              </SdsTableSectionAccordion>
              <SdsTableSectionAccordion :is-show="canEdit">
                <template #title
                  >{{ $t(sharedMessages.checklist)
                  }}<span v-if="locale !== 'ja-JP'">
                    (Japanese only)</span
                  ></template
                >
                <template #content>
                  <SdsTableSection0DynamicList
                    :dynamic-lists="dynamicLists"
                    :dynamic-list-result="dynamicListResult"
                    :is-editing="isEditing && canEdit"
                    :sds-id="uuid"
                    @editDynamicListResult="editDynamicListResult"
                    @addDynamicListResult="addDynamicListResult"
                    @deleteDynamicListResult="deleteDynamicListResult"
                  />
                </template>
              </SdsTableSectionAccordion>

              <!--<SdsTableSectionAccordion :is-show="true">
                <template #title>チェックリスト</template>
                <template #content>
                  <v-simple-table dense class="pb-5 px-5">
                    <thead>
                      <tr>
                        <th class="px-2 text-left font-weight-bold">名前</th>
                        <th class="px-2 text-left font-weight-bold" style="min-width: 40px;">該非</th>
                        <th class="px-2 text-left font-weight-bold" style="min-width: 40px;">要因</th>
                        <th class="px-2 text-left font-weight-bold" style="min-width: 40px;">メモ</th>
                      </tr>
                    </thead>
                    <tbody>
                      <tr
                        v-for="update, updateIndex in checkProps.check_list.value"
                        :key="updateIndex"
                      >
                        <td class="px-2">{{ update.name }}</td>
                        <td class="px-2">
                          <v-chip v-if="update.is_applicable" small>非該当</v-chip>
                        </td>
                        <td class="px-2">{{ update.factor }}</td>
                        <td class="px-2">{{ update.memo }}</td>
                      </tr>
                    </tbody>
                  </v-simple-table>
                </template>
              </SdsTableSectionAccordion>-->
            </v-tab-item>
            <v-tab-item class="pa-3 scrollable-tab">
              <div>
                <SdsTableEditHistory
                  :sds-edit-histories="editHistories.editHistories"
                  :is-active-feature="
                    isFeatureActive(COMPANY_FEATURES.MANAGE_SDS_EDIT_HISTORY)
                  "
                />
              </div>
            </v-tab-item>
          </v-tabs>
        </div>
        <div
          class="pdf-sticky"
          :class="{
            'col-6': selectedPdfDisplayDetailViewOption === 'default',
            'col-4': selectedPdfDisplayDetailViewOption === 'min',
            'col-8': selectedPdfDisplayDetailViewOption === 'max',
          }"
        >
          <PdfViewer
            :file-name="props.name"
            :pdf="pdf"
            :pdpage-scalef-app="pdpageScalefApp"
          >
          </PdfViewer>
        </div>
      </div>
    </div>
  </v-navigation-drawer>
</template>

<script setup lang="ts">
import { defineMessages } from '@/lib/i18n';
import { nonNullable } from '@/utils/nonNullable';
import { useCompanyFeatureComposable } from '@/composables/useCompanyFeatures';
import { usePermissionComposable } from '@/composables/usePermission';
import {
  PropType,
  computed,
  onBeforeMount,
  onMounted,
  reactive,
  ref,
  watch,
  watchEffect,
} from 'vue';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { SdsEditHistoryResponse } from '@/interfaces/model/general/sds';
import { FormItem } from '@/interfaces/lib/model';
import { Department } from '@/interfaces/model/general/department';
import {
  Sds,
  AssistantLogCrossCheck,
  SdsDynamicListResult,
  SdsProduct,
  SdsSection15,
  SdsSection1Importer,
  SdsSection1Manufacturer,
  SdsSection2,
  SdsSection2Label,
  SdsSection3,
  SdsSection8,
  SdsSection8ACGIH,
  SdsSection8DNELDMEL,
  SdsSection8JSOH,
  SdsSection9,
  SdsSection9BoilingPoint,
  SdsSection9FlashPoint,
  SdsEditHistory,
  SdsEditHistoryDetail,
} from '@/interfaces/model/general/sds';
import { User } from '@/interfaces/vuex/user';
import { getPdfDisplayOptions } from '@/lib/formItem';
import { StatusId, RevisionStatus } from '@/lib/enum';
import { formatToDateTime, fromISO, latest } from '@/utils/datetime';

import PdfViewer from '@/views/dashboard/PdfViewer.vue';
import ReAnalysisSds from '@/views/dashboard/sdsDrawer/ReAnalysisSds.vue';
import SdsTableSectionDefault from '@/views/dashboard/sdsDrawer/SdsTableSectionDefault.vue';
import SdsTableSectionAccordionDefault from '@/views/dashboard/sdsDrawer/SdsTableSectionAccordionDefault.vue';
import SdsTableSection0 from '@/views/dashboard/sdsDrawer/SdsTableSection0.vue';
import SdsTableSection0DynamicList from '@/views/dashboard/sdsDrawer/SdsTableSection0DynamicList.vue';
import SdsTableSection14 from '@/views/dashboard/sdsDrawer/SdsTableSection14.vue';
import SdsTableSection15 from '@/views/dashboard/sdsDrawer/SdsTableSection15.vue';
import SdsTableSection15Material from '@/views/dashboard/sdsDrawer/SdsTableSection15Material.vue';
import SdsTableSection1Importer from '@/views/dashboard/sdsDrawer/SdsTableSection1Importer.vue';
import SdsTableSection1Manufacturer from '@/views/dashboard/sdsDrawer/SdsTableSection1Manufacturer.vue';
import SdsTableSection2Ghs from '@/views/dashboard/sdsDrawer/SdsTableSection2GHS.vue';
import SdsTableSection2Label from '@/views/dashboard/sdsDrawer/SdsTableSection2Label.vue';
import SdsTableSection3 from '@/views/dashboard/sdsDrawer/SdsTableSection3.vue';
import SdsTableSection3Material from '@/views/dashboard/sdsDrawer/SdsTableSection3Material.vue';
import SdsTableSection3Impurity from '@/views/dashboard/sdsDrawer/SdsTableSection3Impurity.vue';
import SdsTableSection8 from '@/views/dashboard/sdsDrawer/SdsTableSection8.vue';
import SdsTableSection8ACGIH from '@/views/dashboard/sdsDrawer/SdsTableSection8ACGIH.vue';
import SdsTableSection8DNELDMEL from '@/views/dashboard/sdsDrawer/SdsTableSection8DNELDMEL.vue';
import SdsTableSection8JSOH from '@/views/dashboard/sdsDrawer/SdsTableSection8JSOH.vue';
import SdsTableSection9 from '@/views/dashboard/sdsDrawer/SdsTableSection9.vue';
import SdsTableSection9BoilingPoint from '@/views/dashboard/sdsDrawer/SdsTableSection9BoilingPoint.vue';
import SdsTableSection9FlashPoint from '@/views/dashboard/sdsDrawer/SdsTableSection9FlashPoint.vue';
import SdsTableSectionAccordion from '@/views/dashboard/sdsDrawer/SdsTableSectionAccordion.vue';
import SdsTableEditHistory from '@/views/dashboard/sdsDrawer/SdsTableEditHistory.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import { Attachment } from '@/interfaces/model/general/attachment';
import { i18n } from '@/plugins/vue-i18n';
import sharedMessages from '@/lib/shared-messages';
import { ProductCode } from '@/interfaces/model/general/product_code';
import { readUserLocale } from '@/store/main/getters';
import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import { formatToDate } from '@/utils/datetime';

const $t = i18n.t.bind(i18n);
const locale = computed(() => readUserLocale(store));
const pdfDisplayOptions = getPdfDisplayOptions();
const company = reactive({ ...readCompany(store) });

const { isFeatureActive, COMPANY_FEATURES } = useCompanyFeatureComposable();

const m = defineMessages({
  loadingData: 'データを読み込んでいます',
  save: '保存',
  sdsInfo: 'SDS情報',
  checkItems: 'チェック項目',
  editHistory: '履歴',
  basicInfo: '0. 基礎情報',
  chemicalAndCompanyInfoManufacturer: '1. 化学品及び会社情報(製造者)',
  chemicalAndCompanyInfoImporter: '1. 化学品及び会社情報(輸入者・販売者)',
  summaryOfHazard: '2. 危険有害性の要約',
  ghsLabel: '2. GHSラベル',
  compositionAndInformation: '3. 組成及び成分情報',
  exposureLimits: '8. 曝露限界値',
  acgihOel: 'ACGIH・ACGIH OEL',
  jsohOel:
    '日本産業衛生学会（産衛学会） ; Japanese Society of Occupational Health（JSOH）、OEL',
  dnelDmel: 'DNEL・DMEL',
  physicalAndChemicalProperties: '9. 物理的及び化学的性質',
  transportationPrecautions: '14. 輸送上の注意',
  applicableLaws: '15. 適用法令',
  applicableLawsPerMaterial: '15. 適用法令(含有成分)',
  latest: '最新',
  revisionDate: '改訂日',
  viewDetails: '詳細を見る',
  selectProductToInput: '製品を選択すると入力できるようになります',
  copyUrl: 'URLをコピーする',
  companyNameManufacturer: '会社名（製造者）',
  possibleContains:
    '安衛法：ラベル表示・SDS交付の義務化対象物質（リスクアセスメント対象物質）を含む可能性のあるSDS',
  copiedUrl: 'URLをコピーしました',
  copyFailed: 'URLをコピーに失敗しました',
  versionInfo: 'バージョン情報',
  versionList: 'バージョン一覧',
});

const props = defineProps({
  activeSds: {
    type: Object as () => Sds,
    required: true,
  },
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  materialFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
    required: true,
  },
  isEditing: {
    type: Boolean,
    defalt: false,
    required: true,
  },
  isLoadingSds: {
    type: Boolean,
    defalt: false,
    required: true,
  },
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
    required: true,
  },
  pdf: {
    type: String,
    default: '',
    required: true,
  },
  uuid: {
    type: String,
    default: '',
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
  },
  name: {
    type: String,
    default: '',
  },
  publishedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  revisedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  createdAt: {
    type: String,
    required: true,
  },
  updatedAt: {
    type: String,
    required: true,
  },
  uploadUser: {
    type: Object as PropType<User | null>,
    default: null,
  },
  assigneeUsers: {
    type: Array as PropType<Array<User>>,
    default: () => [],
  },
  companyUsers: {
    type: Array as PropType<User[]>,
    default: () => [],
  },
  supplierConfirmedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  assessedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  statusId: {
    type: Number,
    required: true,
  },
  adminNote: {
    type: String,
    required: true,
  },
  note: {
    type: String,
    required: true,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
    required: true,
  },
  sdsSection8List: {
    type: Array as PropType<Array<SdsSection8>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  unNumber: {
    type: String,
    required: true,
  },
  hasPrevSds: {
    type: Boolean,
  },
  hasNextSds: {
    type: Boolean,
  },
  width: {
    type: String,
    default: '70%',
    required: false,
  },
  canExportCreateSimpleCount: {
    type: Number,
    default: 0,
    required: false,
  },
  canExportCreateSimpleCountV3: {
    type: Number,
    default: 0,
    required: false,
  },
  dynamicLists: {
    type: Array as PropType<Array<DynamicList>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  dynamicListResult: {
    type: Array as PropType<Array<SdsDynamicListResult>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  assistantLogCrossChecks: {
    type: Array as PropType<Array<AssistantLogCrossCheck>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  attachments: {
    type: Array as PropType<Array<Attachment>>,
    default: () => [],
  },
  productCodes: {
    type: Array as PropType<Array<ProductCode>>,
    default: () => [],
  },
  fileTags: {
    type: Array as PropType<Array<TagResponse>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  departments: {
    type: Array as PropType<Array<Department>>,
    // required: true, // TODO: 利用箇所で設定されていない場合があったので、コメントアウト
    default: () => [],
  },
  companyDepartments: {
    type: Array as PropType<Array<Department>>,
    required: true,
  },
  statusOptions: {
    type: Array as PropType<{ value: string; state: string }[]>,
    required: false,
    default: () => [],
  },
  sdsEditHistories: {
    type: Array as PropType<Array<SdsEditHistoryResponse>>,
    default: () => [],
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', bool: boolean): void;
  (e: 'update:isEditing', bool: boolean): void;
  (e: 'showPrevSds'): void;
  (e: 'showNextSds'): void;
  (e: 'update:showSdsDetailView', bool: boolean): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'update:name', d: string): void;
  (e: 'update:publishedAt', d: string | null): void;
  (e: 'update:revisedAt', d: string | null): void;
  (e: 'update:assessedAt', d: string | null): void;
  (e: 'update:statusId', d: number): void;
  (e: 'update:note', d: string): void;
  (e: 'update:pdf', d: string): void;
  (e: 'update:attachments', d: Array<Attachment>): void;
  (e: 'update:assigneeUsers', users: Array<User>): void;
  (e: 'update:departments', departments: Department[]): void;
  (e: 'updateCompanySds', tags: TagResponse[], departments: Department[]): void;
  (e: 'update:products', d: Array<SdsProduct>): void;
  (e: 'update:sdsSection8List', data: Array<SdsSection8>): void;
  (e: 'update:unNumber', data: string): void;
  (e: 'update:productCodes', data: Array<ProductCode>): void;
  (e: 'update:fileTags', data: Array<TagResponse>): void;
  (e: 'cancelEdit'): void;
  (
    e: 'editDynamicListResult',
    sdsId: string,
    dynamicListId: number,
    dynamicListResult: SdsDynamicListResult
  ): void;
  (e: 'addDynamicListResult', sdsId: string, dynamicListId: number): void;
  (e: 'deleteDynamicListResult', sdsId: string, dynamicListId: number): void;
  (
    e: 'editDynamicListResult',
    sdsId: string,
    dynamicListId: string,
    dynamicListResult: SdsDynamicListResult
  ): void;
  (e: 'exportCreateSimple', sdsId: string): void;
  (e: 'exportCreateSimpleV3', sdsId: string): void;
}>();

const { hasSdsEditPermission, hasSdsRequestPermission } =
  usePermissionComposable();

const updatableValuesNum = StatusId.updatableValues();
const canEdit = computed(() => {
  return updatableValuesNum.includes(props.statusId);
});

const modalSupplierConfirmedAt = ref<boolean>(false);

const closeSupplierConfirmedAtModal = () => {
  modalSupplierConfirmedAt.value = false;
};

const isValidSection1Manufacturers = ref<Array<Array<boolean>>>([]);
const isValidSection1Importers = ref<Array<Array<boolean>>>([]);
const isValidSection2Ghs = ref<Array<boolean>>([]);
const isValidSection2Label = ref<Array<boolean>>([]);
const isValidSection3 = ref<Array<Array<boolean>>>([]);
const isValidSection3Impurity = ref<Array<Array<boolean>>>([]);
const isValidSection8 = ref<Array<boolean>>([]);
const isValidSection8ACGIH = ref<Array<Array<boolean>>>([]);
const isValidSection8JSOH = ref<Array<Array<boolean>>>([]);
const isValidSection8DNELDMEL = ref<Array<Array<boolean>>>([]);
const isValidSection9 = ref<Array<Array<boolean>>>([]);
const isValidSection9NewFlashPoint = ref<boolean>(false);
const isValidSection9NewBoilingPoint = ref<boolean>(false);
const isValidSection14 = ref<boolean>(false);
const isValidSection15 = ref<Array<Array<boolean>>>([]);
const selectedPdfDisplayDetailViewOption =
  ref<(typeof pdfDisplayOptions)[0]['value']>('default');
const fileTags = ref<TagResponse[]>([
  ...props.fileTags.map((t) => ({ id: t.id, name: t.name })),
]);
const productIndex = ref<number>(0);
const textToCopy = ref<string>('');
const tooltipMessage = ref<string>($t(m.copyUrl));
const isUploading = ref<boolean>(false);

const generateUrl = (uuid): string => {
  const protocol = window.location.protocol;
  const host = window.location.host;
  const url = `${protocol}//${host}/#/dashboard/sds/index?uuid=${uuid}`;
  return url;
};

const editHistories = computed(() => {
  const { companyUsers, products } = props;
  const userMap = new Map(companyUsers.map((user) => [user.uuid, user]));
  const productMap = new Map(products.map((product) => [product.id, product]));

  const histories = props.sdsEditHistories;
  histories.sort(
    (a, b) => fromISO(b.edited_at).valueOf() - fromISO(a.edited_at).valueOf()
  );
  return {
    editHistories: histories
      .filter((history) => {
        return (
          userMap.has(history.user_id) &&
          history.details.every((detail) => {
            return (
              !detail.sds_product_id || productMap.has(detail.sds_product_id)
            );
          })
        );
      })
      .map((history): SdsEditHistory => {
        const details = history.details.map((detail): SdsEditHistoryDetail => {
          const sdsProduct = detail.sds_product_id
            ? productMap.get(detail.sds_product_id)
            : null;
          return {
            ...detail,
            sds_product: !sdsProduct
              ? null
              : {
                  id: sdsProduct.id,
                  name: sdsProduct.name,
                },
          };
        });
        const user = userMap.get(history.user_id);
        return {
          uuid: history.uuid,
          sds_id: history.sds_id,
          edited_at: history.edited_at,
          created_at: history.created_at,
          updated_at: history.updated_at,
          user: {
            uuid: user?.uuid ?? '',
            first_name: user?.first_name ?? '',
            last_name: user?.last_name ?? '',
            middle_name: user?.middle_name ?? '',
          },
          details,
        };
      }),
  };
});

const checkProps = computed(() => {
  const {
    revision_status,
    sds_products,
    revised_at: activeSdsRevisedAt,
    same_name_sds_info,
    supplier_confirmed_at,
  } = props.activeSds;

  return {
    product_names: {
      title: $t(sharedMessages.productName),
      type: 'list',
      value: sds_products.map((product) => product.name),
    },
    manufacturer_names: {
      title: $t(m.companyNameManufacturer),
      value: sds_products?.reduce(
        (manufacturers, product) => [
          ...manufacturers,
          ...(product?.sds_section1_manufacturers || []).map(
            (manufacturer) => manufacturer.name
          ),
        ],
        []
      ),
    },
    revision_date: {
      title: $t(m.revisionDate),
      value: formatToDate(activeSdsRevisedAt),
    },
    supplier_confirmed_at: {
      title: $t(sharedMessages.supplierConfirmedAt),
      value: formatToDate(supplier_confirmed_at),
    },
    revision_status: {
      title: $t(sharedMessages.revisionStatus),
      type: 'revision_status',
      value: RevisionStatus[revision_status],
    },
    update_infos: {
      title: $t(m.versionList),
      type: 'table',
      value: same_name_sds_info.map(
        (
          {
            name,
            revised_at,
            uuid,
            /* TODO: put revision_status here after revision_group_uuid is implemented */
          },
          index
        ) => ({
          name,
          revised_at,
          url: generateUrl(uuid),
          isLatest: index === 0 && activeSdsRevisedAt < revised_at,
        })
      ),
    },
    alerts: [],
    check_list: [
      {
        name: $t(m.possibleContains),
        is_applicable: true,
        factor: '-',
        memo: '-',
      },
    ],
  };
});

const section15WithoutMaterialList = computed(() => {
  return (currentSection15.value || []).filter(
    (s15) => !Array.isArray(s15.material_list) || s15.material_list.length === 0
  );
});
const section15WithMaterialList = computed(() => {
  return (currentSection15.value || []).filter(
    (s15) => Array.isArray(s15.material_list) && s15.material_list.length > 0
  );
});

const copyText = async () => {
  try {
    await navigator.clipboard.writeText(textToCopy.value);
    tooltipMessage.value = $t(m.copiedUrl);
    setTimeout(() => {
      tooltipMessage.value = $t(m.copyUrl);
    }, 2000);
  } catch (err) {
    tooltipMessage.value = $t(m.copyFailed);
  }
};

const startEdit = () => {
  updateIsEditing(true);
};

// 保存完了時とキャンセル時で挙動を変える。キャンセルをクリックしたら入力前に戻るようにする
const cancelEdit = () => {
  emits('cancelEdit');
  updateIsEditing(false);
};

const endEdit = () => {
  updateIsEditing(false);
};

const currentAcgihs = computed((): Array<SdsSection8ACGIH> => {
  return props.products[productIndex.value]?.sds_section8_acgih_list;
});

const currentJsohs = computed((): Array<SdsSection8JSOH> => {
  return props.products[productIndex.value]?.sds_section8_jsoh_list;
});

const currentDnelDmels = computed((): Array<SdsSection8DNELDMEL> => {
  return props.products[productIndex.value]?.sds_section8_dnel_dmel_list;
});

const currentSection15 = computed((): Array<SdsSection15> => {
  return props.products[productIndex.value]?.sds_section15_list;
});

const updateName = (e: string) => {
  emits('update:name', e);
};

const updateSupplierConfirmedAt = (e: string | null) => {
  emits('update:supplierConfirmedAt', e);
};

const updateAssessedAt = (e: string | null) => {
  emits('update:assessedAt', e);
};

const showPrevSds = () => {
  emits('showPrevSds');
};

const showNextSds = () => {
  emits('showNextSds');
};

const closeSdsDetail = () => {
  emits('update:showSdsDetailView', false);

  updateIsEditing(false);
};

const updateProductFormItems = (data: Array<FormItem>): void => {
  emits('update:productFormItems', data);
};

const updateAttachments = (data: Array<Attachment>): void => {
  emits('update:attachments', data);
};

const updateProducts = (data: Array<SdsProduct>): void => {
  emits('update:products', data);
};

const updateSection1Manufacturers = (e: Array<SdsSection1Manufacturer>) => {
  const updatedData = structuredClone(props.products);
  updatedData[productIndex.value].sds_section1_manufacturers = e;

  emits('update:products', updatedData);
};

const updateSection1Importers = (e: Array<SdsSection1Importer>) => {
  const updatedData = structuredClone(props.products);
  updatedData[productIndex.value].sds_section1_importers = e;

  emits('update:products', updatedData);
};

const updateSection2 = (e: Array<SdsSection2>) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_list = e;

  emits('update:products', updatedData);
};

const updateSection2Label = (e: SdsSection2Label) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label = e;

  emits('update:products', updatedData);
};

const updateSection3 = (e: SdsSection3) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3 = e;

  emits('update:products', updatedData);
};

const updateSection8 = (e: SdsSection8, section8Index: number) => {
  const updatedData = [...props.sdsSection8List];
  updatedData[section8Index] = e;

  emits('update:sdsSection8List', updatedData);
};

const updateSection8ACGIH = (e: Array<SdsSection8ACGIH>): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list = e;

  emits('update:products', updatedData);
};

const updateSection8DNELDMEL = (e: Array<SdsSection8DNELDMEL>): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list = e;

  emits('update:products', updatedData);
};

const updateSection8JSOH = (e: Array<SdsSection8JSOH>): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list = e;

  emits('update:products', updatedData);
};

const updateSection9 = (e: Array<SdsSection9>) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list = e;

  emits('update:products', updatedData);
};

const updateSection9FlashPoint = (e: Array<SdsSection9FlashPoint>): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_flash_point_list = e;

  emits('update:products', updatedData);
};

const updateSection9BoilingPoint = (
  e: Array<SdsSection9BoilingPoint>
): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_boiling_point_list = e;

  emits('update:products', updatedData);
};

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};

const updateSection15WithoutMaterialList = (e: Array<SdsSection15>) => {
  const updatedData = [...props.products];
  const productToUpdate = { ...updatedData[productIndex.value] };

  // Keep items that have a non-empty material_list
  const withMaterials = (productToUpdate.sds_section15_list || []).filter(
    (s15) => Array.isArray(s15.material_list) && s15.material_list.length > 0
  );
  // Combine with new items (those without materials)
  productToUpdate.sds_section15_list = [...withMaterials, ...e];
  updatedData[productIndex.value] = productToUpdate;
  emits('update:products', updatedData);
};

const updateSection15WithMaterialList = (e: Array<SdsSection15>) => {
  const updatedData = [...props.products];
  const productToUpdate = { ...updatedData[productIndex.value] };

  // Keep items that have NO material_list or an empty one
  const withoutMaterials = (productToUpdate.sds_section15_list || []).filter(
    (s15) => !Array.isArray(s15.material_list) || s15.material_list.length === 0
  );
  // Combine with new items (those with materials)

  // Filter out SdsSection15 where all law_id, regulation1_id-5_id, and text are empty/falsy
  const filteredE = e.filter((s15) => {
    return !!(
      (s15.material_list && s15.material_list.length > 0) ||
      s15.law_id ||
      s15.regulation1_id ||
      s15.regulation2_id ||
      s15.regulation3_id ||
      s15.regulation4_id ||
      s15.regulation5_id ||
      (s15.text && s15.text.trim())
    );
  });
  productToUpdate.sds_section15_list = [...withoutMaterials, ...filteredE];
  updatedData[productIndex.value] = productToUpdate;
  emits('update:products', updatedData);
};

const resetProductIndex = () => {
  productIndex.value = 0;
};

const updateIsEditing = (e: boolean) => {
  emits('update:isEditing', e);
};

const updateCompanySds = (tags: TagResponse[], departments: Department[]) => {
  emits('updateCompanySds', tags, departments);
};

const updatePublishedAt = (e: string | null) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: string | null) => {
  emits('update:revisedAt', e);
};

const updateStatusId = (e: number) => {
  emits('update:statusId', e);
};

const updateNote = (e: string) => {
  emits('update:note', e);
};

const updatePdf = (e: string) => {
  emits('update:pdf', e);
};

const updateProductCodes = (data: Array<ProductCode>) => {
  emits('update:productCodes', data);
};

const updateFileTags = (e: Array<TagResponse>) => {
  emits('update:fileTags', e);
};

const updateAssigneeUsers = (e: User[]) => {
  emits('update:assigneeUsers', e);
};

const updateFileDepartments = (e: Array<Department>) => {
  emits('update:departments', e);
};

const exportCreateSimple = (sdsId: string) => {
  emits('exportCreateSimple', sdsId);
};

const exportCreateSimpleV3 = (sdsId: string) => {
  emits('exportCreateSimpleV3', sdsId);
};

const editDynamicListResult = (
  sdsId: string,
  dynamicListId: number,
  dynamicListResult: SdsDynamicListResult
) => {
  emits('editDynamicListResult', sdsId, dynamicListId, dynamicListResult);
};

const addDynamicListResult = (sdsId: string, dynamicListId: number) => {
  emits('addDynamicListResult', sdsId, dynamicListId);
};

const deleteDynamicListResult = (sdsId: string, dynamicListId: number) => {
  emits('deleteDynamicListResult', sdsId, dynamicListId);
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayDetailViewOption.value == 'max'
    ? 'page-width'
    : 'page-fit';
});

watchEffect((): void => {
  const isValid =
    isValidSection1Manufacturers.value.flat().every((value) => value == true) &&
    isValidSection1Importers.value.flat().every((value) => value == true) &&
    isValidSection2Ghs.value.flat().every((value) => value == true) &&
    isValidSection2Label.value.flat().every((value) => value == true) &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection3Impurity.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value &&
    isValidSection15.value.flat().every((value) => value == true);
  emits('update:isValid', isValid);
});

const lastCrossCheckEndedAt = computed(() => {
  if (
    !props.assistantLogCrossChecks ||
    props.assistantLogCrossChecks.length === 0
  ) {
    return;
  }
  const endedAtList = props.assistantLogCrossChecks
    .filter((item) => !item.deleted_at)
    .map((item) => item.ended_at)
    .filter(nonNullable);
  return latest(...endedAtList.map((x) => fromISO(x)))?.toString();
});

const lastUpdatedAt = computed(() => {
  const updatedAtList: Array<string> = [];
  updatedAtList.push(props.updatedAt);
  for (const product of props.products) {
    updatedAtList.push(product.updated_at);
    updatedAtList.push(product.sds_section2_label.updated_at);
    updatedAtList.push(
      ...product.sds_section1_importers.map((x) => x.updated_at)
    );
    updatedAtList.push(
      ...product.sds_section1_manufacturers.map((x) => x.updated_at)
    );
    updatedAtList.push(...product.sds_section2_list.map((x) => x.updated_at));
    updatedAtList.push(...product.sds_section9_list.map((x) => x.updated_at));

    for (const material of product.sds_section3.material_list) {
      updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      updatedAtList.push(material.updated_at);
    }

    for (const section8 of product.sds_section8_acgih_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section8 of product.sds_section8_jsoh_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section8 of product.sds_section8_dnel_dmel_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section15 of product.sds_section15_list) {
      updatedAtList.push(...section15.material_list.map((x) => x.updated_at));
      updatedAtList.push(section15.updated_at);
      for (const material of section15.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }
  }
  updatedAtList.push(...props.sdsSection8List.map((x) => x.updated_at));
  const maxUpdatedAt = latest(...updatedAtList.map((x) => fromISO(x)));

  return formatToDateTime(maxUpdatedAt?.toString());
});

onBeforeMount(() => {
  isValidSection1Importers.value = props.products.map((product) => {
    return product.sds_section1_importers.map(() => {
      return true;
    });
  });
  isValidSection1Manufacturers.value = props.products.map((product) => {
    return product.sds_section1_manufacturers.map(() => {
      return true;
    });
  });
  isValidSection2Label.value = props.products.map(() => {
    return true;
  });
  isValidSection3.value = props.products.map((product) => {
    return product.sds_section3.material_list.map(() => {
      return true;
    });
  });
  isValidSection3Impurity.value = props.products.map((product) => {
    return product.sds_section3.impurity_list.map(() => {
      return true;
    });
  });
  isValidSection8ACGIH.value = props.products.map((product) => {
    return product.sds_section8_acgih_list.map(() => {
      return true;
    });
  });
  isValidSection8JSOH.value = props.products.map((product) => {
    return product.sds_section8_jsoh_list.map(() => {
      return true;
    });
  });
  isValidSection8DNELDMEL.value = props.products.map((product) => {
    return product.sds_section8_dnel_dmel_list.map(() => {
      return true;
    });
  });
  isValidSection15.value = props.products.map((product) => {
    return product.sds_section15_list.map(() => {
      return true;
    });
  });
  isValidSection9.value = props.products.map((product) => {
    return product.sds_section9_list.map(() => {
      return true;
    });
  });
});

watch(
  () => props.products,
  (next, prev) => {
    if (next.length != prev.length) {
      isValidSection1Importers.value = next.map((product) => {
        return product.sds_section1_importers.map(() => {
          return true;
        });
      });
      isValidSection1Manufacturers.value = next.map((product) => {
        return product.sds_section1_manufacturers.map(() => {
          return true;
        });
      });
      isValidSection2Label.value = props.products.map(() => {
        return true;
      });
      isValidSection3.value = next.map((product) => {
        return product.sds_section3.material_list.map(() => {
          return true;
        });
      });
      isValidSection3Impurity.value = next.map((product) => {
        return product.sds_section3.impurity_list.map(() => {
          return true;
        });
      });
      isValidSection8ACGIH.value = next.map((product) => {
        return product.sds_section8_acgih_list.map(() => {
          return true;
        });
      });
      isValidSection8JSOH.value = next.map((product) => {
        return product.sds_section8_jsoh_list.map(() => {
          return true;
        });
      });
      isValidSection8DNELDMEL.value = next.map((product) => {
        return product.sds_section8_dnel_dmel_list.map(() => {
          return true;
        });
      });
      isValidSection9.value = next.map((product) => {
        return product.sds_section9_list.map(() => {
          return true;
        });
      });
      isValidSection15.value = next.map((product) => {
        return product.sds_section15_list.map(() => {
          return true;
        });
      });
    }
  },
  { deep: true }
);

watch(
  () => props.uuid,
  (newUuid, oldUuid) => {
    if (newUuid !== oldUuid) {
      const url = generateUrl(props.uuid);
      textToCopy.value = url;
    }
  }
);

watch(
  () => props.fileTags,
  () =>
    (fileTags.value = [
      ...props.fileTags.map((t) => ({ id: t.id, name: t.name })),
    ])
);

onMounted(async () => {
  const url = generateUrl(props.uuid);
  textToCopy.value = url;
});
</script>

<style scoped>
.sds-detail-view {
  z-index: 30 !important;
}
.height-auto {
  height: auto;
}
.pdf-sticky {
  top: 64px;
  position: sticky;
  align-self: flex-start;
}

.pdf-size-selector-wrapper {
  width: 260px;
  margin-left: auto;
  margin-right: 50px;
}

.pdf-size-selector {
  flex: 1 1 auto;
}

.section-closed {
  display: none;
}

.header {
  width: 100%;
  position: absolute;
  top: 0;
  z-index: 1;
}

.drawer-content {
  padding: 64px 0 0;
}

.action-button-wrapper {
  flex: 0 0 auto;
}

.drawer-close-button {
  width: 40px !important;
  height: 40px !important;
}

.content-title {
  flex: 1 1 auto;
  font-size: 20px;
  font-weight: 600;
  text-overflow: ellipsis;
  padding-left: 0 !important;
}

.sds-swich-button {
  width: 30px !important;
  height: 30px !important;
}
.scrollable-tab {
  &:before {
    box-shadow: 0px 10px 5px -10px rgba(0, 0, 0, 0.45) inset;
    content: '';
    height: 10px;
    position: absolute;
    top: 0;
    left: 0px;
    right: 0;
    z-index: 100;
  }
  background-color: #f7f8f9;
  max-height: calc(100vh - 210px);
  overflow-y: auto;
}

.sds-tabs {
  .v-tab:not(:last-child) {
    border-right: 1px solid #bdbdbd;
  }
}
</style>
