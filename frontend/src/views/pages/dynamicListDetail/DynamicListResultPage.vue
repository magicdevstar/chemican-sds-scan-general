<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start mb-3">
          <router-link :to="{ name: 'sdsDynamicList' }">
            <div class="font-bold primary--text">
              {{ $t(m.backToList) }}
            </div>
          </router-link>
          <v-spacer></v-spacer>
        </div>
        <div class="align-start mt-5">
          <h2 class="font-bold" style="font-size: 20px">
            {{ dynamicList.name }}
          </h2>
          <div class="d-flex flex-row align-start mt-2">
            <div class="mr-2">
              {{ $t(sharedMessages.lastUpdatedDate) }}:
              {{ formatToDate(dynamicList.updated_at) }}
            </div>
            <div class="ml-2">
              {{ $t(sharedMessages.creator) }}:
              {{ $t(sharedMessages.defaultUser) }}
            </div>
          </div>
        </div>
        <div
          class="mt-8 description-text"
          style="
            background-color: white;
            border-radius: 3px;
            color: #6c6c6c;
            padding: 15px;
          "
        >
          {{ dynamicList.description }}
        </div>
        <div
          v-if="dynamicList.version_details.length > 0"
          class="text-left mt-5 text-subtitle-1"
        >
          <div class="update-history-title">
            {{ $t(m.extractionConditionUpdateHistory) }}
          </div>
          <div
            v-for="(d, index) in dynamicList.version_details"
            :key="index"
            class="update-item"
          >
            <div class="update-header">
              <span class="version-name">{{ d.version_name }}</span>
            </div>
            <div class="update-details">
              <div>
                <span class="update-date"
                  >{{ $t(m.dateUpdated) }}:
                  {{ formatToDate(d.updated_at) }}</span
                >
                <span class="updated-user"
                  >{{ $t(m.updatedBy) }}: {{ d.updated_user_name }}</span
                >
              </div>
              <p class="update-content">
                {{ $t(m.updatedContent) }}: {{ d.update_content }}
              </p>
            </div>
          </div>
        </div>
        <div class="text-left mt-5 text-subtitle-1">
          <v-icon color="info">mdi-information</v-icon>
          {{
            $t(sharedMessages.checklistCompletionStatus, {
              lastCount: lastCount,
              uploadedTotal: uploadedTotal,
              nextUpdateDate: nextUpdateDate(),
            })
          }}
          <ul class="checklist-info">
            <li>
              {{ $t(sharedMessages.sdsTotalRegistered) }}
            </li>
            <li>{{ $t(sharedMessages.checkFrequency) }}</li>
          </ul>
        </div>
        <div class="d-flex flex-row mt-8">
          <div class="mr-2 text-center text-subtitle-1 py-3 mb-1">
            {{ $t(sharedMessages.targetSDS) }} :
            <i18n :path="sharedMessages.totalItems" style="color: #0f8277">
              <template #total>
                <span class="font-bold" style="font-size: 24px">
                  {{ dynamicList.total }}
                </span>
              </template>
            </i18n>
          </div>
          <v-spacer></v-spacer>
        </div>
        <div class="d-flex flex-row align-start">
          <SdsSearchForm
            :keyword-list.sync="keywordList"
            :disabled="isLoadingSdses"
            @change="resetPagenation(), fetchDynamicListResults()"
          />

          <v-btn
            class="ml-5 custom-form-item primary--text"
            outlined
            :disabled="isLoadingSdses"
            @click="resetPagenation(), fetchDynamicListResults()"
          >
            {{ $t(sharedMessages.search) }}
          </v-btn>

          <v-btn
            outlined
            class="ml-5 custom-form-item primary--text"
            :disabled="isLoadingSdses"
            @click="toggleFilterPane"
          >
            <v-icon left>mdi-filter</v-icon>
            {{ $t(sharedMessages.filter) }}
          </v-btn>

          <v-spacer></v-spacer>
          <div class="d-flex justify-content-end">
            <div class="d-flex flex-row align-end fill-height">
              <v-btn
                :disabled="!hasPermission(P.CHECK_LIST_EXPORT)"
                class="ml-5 custom-form-item primary--text"
                outlined
                @click="exportDynamicListResults"
              >
                {{ $t(m.bulkExport) }}
              </v-btn>
            </div>
          </div>
        </div>
        <div class="py-2">
          <div class="d-flex flex-column justify-content-start">
            <span v-if="hasFilterCriteria" class="mr-2 mb-1 body-2">
              {{ $t(sharedMessages.currentSearchCriteria) }}:
            </span>
            <div class="d-flex align-center justify-content-start">
              <div>
                <div
                  v-if="
                    filterCriteria.pdfName ||
                    filterCriteria.productName ||
                    filterCriteria.note ||
                    filterCriteria.cause
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <v-chip
                    v-if="filterCriteria.pdfName"
                    close
                    small
                    class="mr-2"
                    @click:close="removePdfName()"
                  >
                    {{ $t(sharedMessages.sdsName) }}:
                    {{ filterCriteria.pdfName }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.productName"
                    close
                    small
                    class="mr-2"
                    @click:close="removeProductName()"
                  >
                    {{ $t(sharedMessages.productName) }}:
                    {{ filterCriteria.productName }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.note"
                    close
                    small
                    class="mr-2"
                    @click:close="removeNote()"
                  >
                    {{ $t(sharedMessages.note) }}:
                    {{ filterCriteria.note }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.cause"
                    close
                    small
                    class="mr-2"
                    @click:close="removeCause()"
                  >
                    {{ $t(sharedMessages.cause) }}:
                    {{ filterCriteria.cause }}
                  </v-chip>
                </div>
                <div
                  v-if="
                    filterCriteria.revisedAtStartDate ||
                    filterCriteria.revisedAtEndDate
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="mr-2 mb-1 body-2">
                    {{ $t(sharedMessages.sdsRevisedAt) }}:
                  </span>
                  <v-chip
                    v-if="filterCriteria.revisedAtStartDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeRevisedAtStartDate()"
                  >
                    {{ $t(sharedMessages.from) }}:
                    {{ filterCriteria.revisedAtStartDate }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.revisedAtEndDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeRevisedAtEndDate()"
                  >
                    {{ $t(sharedMessages.until) }}:
                    {{ filterCriteria.revisedAtEndDate }}
                  </v-chip>
                </div>
                <div
                  v-if="
                    filterCriteria.createdAtStartDate ||
                    filterCriteria.createdAtEndDate
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="mr-2 mb-1 body-2">
                    {{ $t(sharedMessages.pdfUploadDate) }}:
                  </span>
                  <v-chip
                    v-if="filterCriteria.createdAtStartDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeCreatedAtStartDate()"
                  >
                    {{ $t(sharedMessages.from) }}:
                    {{ filterCriteria.createdAtStartDate }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.createdAtEndDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeCreatedAtEndDate()"
                  >
                    {{ $t(sharedMessages.until) }}:
                    {{ filterCriteria.createdAtEndDate }}
                  </v-chip>
                </div>
                <div
                  v-if="
                    filterCriteria.updatedAtStartDate ||
                    filterCriteria.updatedAtEndDate
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="mr-2 mb-1 body-2">
                    {{ $t(sharedMessages.checklistAddDate) }}:
                  </span>
                  <v-chip
                    v-if="filterCriteria.updatedAtStartDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeUpdatedAtStartDate()"
                  >
                    {{ $t(sharedMessages.from) }}:
                    {{ filterCriteria.updatedAtStartDate }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.updatedAtEndDate"
                    close
                    small
                    class="mr-2"
                    @click:close="removeUpdatedAtEndDate()"
                  >
                    {{ $t(sharedMessages.until) }}:
                    {{ filterCriteria.updatedAtEndDate }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.assigneeUsers.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">{{ $t(sharedMessages.assignee) }}: </span
                  >&nbsp;&nbsp;
                  <v-chip
                    v-for="(userId, index) in filterCriteria.assigneeUsers"
                    :key="`user-${index}`"
                    close
                    small
                    class="mr-2"
                    @click:close="removeAssigneeUserId(userId)"
                  >
                    {{ getFullName(userId.uuid) }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.tags.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2">{{ $t(sharedMessages.tag) }}: </span
                  >&nbsp;&nbsp;
                  <v-chip
                    v-for="(tag, index) in filterCriteria.tags"
                    :key="index"
                    close
                    small
                    class="mr-2"
                    @click:close="removeTagsId(tag.id)"
                  >
                    {{ tag.name }}
                  </v-chip>
                </div>
                <div
                  v-if="filterCriteria.departments.length"
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <span class="body-2"
                    >{{ $t(sharedMessages.departments) }}: </span
                  >&nbsp;&nbsp;
                  <v-chip
                    v-for="department in filterCriteria.departments"
                    :key="department.uuid"
                    close
                    small
                    class="mr-2"
                    @click:close="removeDepartmentId(department.uuid)"
                  >
                    {{ department.name }}
                  </v-chip>
                </div>

                <v-divider class="mb-1"></v-divider>

                <div
                  v-if="
                    filterCriteria.isNewSds || filterCriteria.isNewChecklist
                  "
                  class="d-flex align-center justify-content-start mb-1"
                >
                  <v-chip
                    v-if="filterCriteria.isNewSds"
                    close
                    small
                    color="primary"
                    class="mr-2"
                    @click:close="removeIsNewSds()"
                  >
                    {{ $t(sharedMessages.newSds) }}
                  </v-chip>
                  <v-chip
                    v-if="filterCriteria.isNewChecklist"
                    close
                    small
                    color="#cf3916"
                    text-color="white"
                    class="mr-2"
                    @click:close="removeIsNewChecklist()"
                  >
                    {{ $t(sharedMessages.newAddition) }}
                  </v-chip>
                </div>
              </div>

              <v-spacer></v-spacer>

              <v-btn
                v-if="hasFilterCriteria"
                text
                :disabled="isLoadingSdses"
                class="text-decoration-underline"
                @click="resetFilters()"
              >
                {{ $t(sharedMessages.clearFilters) }}
              </v-btn>
            </div>
          </div>
          <p
            v-if="hasFilterCriteria"
            class="py-3 mr-2 mb-1 body-2"
            style="color: #0f8277"
          >
            <i18n
              :path="sharedMessages.searchResultsCount"
              style="color: #0f8277"
            >
              <template #items>
                <span class="font-middle">
                  <i18n :path="sharedMessages.documentCounter">
                    <template #count>
                      <span style="font-size: 20px">{{
                        filteredItemCount
                      }}</span>
                    </template>
                  </i18n>
                </span>
              </template>
            </i18n>
          </p>
        </div>
        <div>
          <v-expand-transition>
            <div v-if="isFilterPanelVisible" class="filter-pane">
              <v-sheet class="pa-5" rounded="lg">
                <v-card-title class="d-flex justify-start">
                  <span class="py-1 rounded accent-font"
                    ><v-icon>mdi-filter</v-icon>
                    {{ $t(sharedMessages.filter) }}</span
                  >
                </v-card-title>
                <v-card-text>
                  <v-row>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.pdfName)
                      }}</span>
                      <v-text-field
                        v-model="tempfilterCriteria.pdfName"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.productName)
                      }}</span>
                      <v-text-field
                        v-model="tempfilterCriteria.productName"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.note)
                      }}</span>
                      <v-text-field
                        v-model="tempfilterCriteria.note"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                    <v-col cols="3" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.cause)
                      }}</span>
                      <v-text-field
                        v-model="tempfilterCriteria.cause"
                        class="pt-2 pb-2"
                        type="plain"
                        outlined
                        dense
                      ></v-text-field>
                    </v-col>
                  </v-row>
                  <v-row>
                    <v-col cols="4" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.sdsRevisedAt)
                      }}</span>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.from)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleRevisedAtStartDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.revisedAtStartDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(1)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.revisedAtStartDate"
                            no-title
                            dense
                            :locale="locale"
                            :max="tempfilterCriteria.revisedAtEndDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(1)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                      <div class="d-flex pt-2 pb-2">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.until)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleRevisedAtEndDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.revisedAtEndDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(2)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.revisedAtEndDate"
                            no-title
                            dense
                            :locale="locale"
                            :min="tempfilterCriteria.revisedAtStartDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(2)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                    </v-col>
                    <v-col cols="4" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.pdfUploadDate)
                      }}</span>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.from)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleCreatedAtStartDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.createdAtStartDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(3)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.createdAtStartDate"
                            no-title
                            dense
                            :locale="locale"
                            :max="tempfilterCriteria.createdAtEndDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(3)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                      <div class="d-flex pt-2 pb-2">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.until)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleCreatedAtEndDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.createdAtEndDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(4)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.createdAtEndDate"
                            no-title
                            dense
                            :locale="locale"
                            :min="tempfilterCriteria.createdAtStartDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(4)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                    </v-col>
                    <v-col cols="4" class="p-2">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.checklistAddDate)
                      }}</span>
                      <div class="d-flex pt-2 pb-2" style="height: 48px">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.from)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleUpdatedAtStartDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.updatedAtStartDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(5)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.updatedAtStartDate"
                            no-title
                            dense
                            :locale="locale"
                            :max="tempfilterCriteria.updatedAtEndDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(5)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                      <div class="d-flex pt-2 pb-2">
                        <span class="subtitle-2 pt-1">{{
                          $t(sharedMessages.until)
                        }}</span>
                        <v-dialog
                          ref="dialog"
                          v-model="isDialogVisibleUpdatedAtEndDate"
                          width="290px"
                        >
                          <template #activator="{ on, attrs }">
                            <v-text-field
                              v-model="tempfilterCriteria.updatedAtEndDate"
                              append-icon="mdi-calendar"
                              v-bind="attrs"
                              outlined
                              dense
                              clearable
                              readonly
                              class="ml-2 h-10"
                              v-on="on"
                              @change="saveDate(6)"
                            ></v-text-field>
                          </template>
                          <v-date-picker
                            v-model="tempfilterCriteria.updatedAtEndDate"
                            no-title
                            dense
                            :locale="locale"
                            :min="tempfilterCriteria.revisedAtStartDate"
                          >
                            <v-spacer></v-spacer>
                            <v-btn text color="primary" @click="saveDate(6)">{{
                              $t(sharedMessages.ok)
                            }}</v-btn>
                          </v-date-picker>
                        </v-dialog>
                      </div>
                    </v-col>
                  </v-row>
                  <v-row>
                    <v-col cols="4">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.assignee)
                      }}</span>
                      <v-select
                        v-model="tempfilterCriteria.assigneeUsers"
                        :items="filteredUsers"
                        :label="$t(sharedMessages.selectPlease)"
                        item-value="uuid"
                        item-text="full_name"
                        multiple
                        hide-details
                        return-object
                      >
                        <template #selection>
                          <!-- for valid space -->
                        </template>
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchUserText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                      <div class="mt-2 d-flex flex-wrap">
                        <v-chip
                          v-for="(
                            userId, index
                          ) in tempfilterCriteria.assigneeUsers"
                          :key="`user-${index}`"
                          close
                          small
                          class="mr-2 mb-2"
                          @click:close="removeAssigneeUserId(userId)"
                        >
                          {{ getFullName(userId.uuid) }}
                        </v-chip>
                      </div>
                    </v-col>
                    <v-col cols="4">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.tag)
                      }}</span>
                      <v-select
                        v-model="tempfilterCriteria.tags"
                        :items="filteredTags"
                        :label="$t(sharedMessages.selectPlease)"
                        multiple
                        hide-details
                        item-value="uuid"
                        item-text="name"
                        return-object
                      >
                        <template #selection>
                          <!-- for valid space -->
                        </template>
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchTagText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                      <div class="mt-2 d-flex flex-wrap">
                        <v-chip
                          v-for="(tag, index) in tempfilterCriteria.tags"
                          :key="index"
                          close
                          small
                          class="mr-2 mb-2"
                          @click:close="removeTagsId(tag.id)"
                        >
                          {{ tag.name }}
                        </v-chip>
                      </div>
                    </v-col>
                    <v-col cols="4">
                      <span class="subtitle-2">{{
                        $t(sharedMessages.departments)
                      }}</span>
                      <v-select
                        v-model="tempfilterCriteria.departments"
                        :items="filteredDepartments"
                        item-value="uuid"
                        item-text="name"
                        :label="$t(sharedMessages.selectPlease)"
                        hide-details
                        multiple
                        return-object
                      >
                        <template #selection>
                          <!-- for valid space -->
                        </template>
                        <template #prepend-item>
                          <v-text-field
                            v-model="searchDepartmentText"
                            prepend-inner-icon="mdi-magnify"
                            outlined
                            hide-details
                            class="mr-2 ml-2"
                            dense
                          ></v-text-field>
                        </template>
                      </v-select>
                      <div class="mt-2 d-flex flex-wrap">
                        <v-chip
                          v-for="(
                            department, index
                          ) in tempfilterCriteria.departments"
                          :key="index"
                          close
                          small
                          class="mr-2 mb-2"
                          @click:close="removeDepartmentId(department.uuid)"
                        >
                          {{ department.name }}
                        </v-chip>
                      </div>
                    </v-col>
                  </v-row>
                  <v-row class="d-flex align-center">
                    <v-checkbox
                      v-model="tempfilterCriteria.isNewSds"
                      class="mr-2 ml-4"
                    >
                      <template #label>
                        <v-chip color="primary" class="chip" small>{{
                          $t(sharedMessages.newSds)
                        }}</v-chip>
                      </template>
                    </v-checkbox>
                    <v-checkbox
                      v-model="tempfilterCriteria.isNewChecklist"
                      class="mr-2 ml-4"
                    >
                      <template #label>
                        <v-chip
                          color="#cf3916"
                          text-color="white"
                          class="chip"
                          small
                          >{{ $t(sharedMessages.newAddition) }}</v-chip
                        >
                      </template>
                    </v-checkbox>
                  </v-row>
                </v-card-text>
                <v-card-actions class="justify-end">
                  <v-btn color="cancel" text @click="cancelFilters">{{
                    $t(sharedMessages.close)
                  }}</v-btn>
                  <v-btn color="primary" text @click="setFilters">{{
                    $t(sharedMessages.apply)
                  }}</v-btn>
                </v-card-actions>
              </v-sheet>
            </div>
          </v-expand-transition>
        </div>
        <DynamicListResultTable
          class="mt-2"
          :sort-state="sortState"
          :items-per-page.sync="limit"
          :page.sync="page"
          :total="total"
          :safety-data-sheets.sync="companyFiles"
          :is-loading="isLoadingSdses"
          :active-sds="activeSds"
          @showSdsDetail="showSdsDetail"
          @onClickProductName="onClickProductName"
          @onClickDepartment="onClickDepartment"
          @onClickTag="onClickTag"
          @toggleSort="toggleSort"
        />
      </div>
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :is-editing.sync="isEditing"
      :is-loading-sds="isLoadingSds"
      :status-list="statusList"
      :show-sds-detail-view.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="sds.uuid"
      :status-id.sync="sds.status_id"
      :published-at.sync="sds.published_at"
      :revised-at.sync="sds.revised_at"
      :created-at="sds.created_at"
      :updated-at="sds.updated_at"
      :supplier-confirmed-at.sync="sds.supplier_confirmed_at"
      :assessed-at.sync="sds.assessed_at"
      :name.sync="sds.name"
      :products.sync="sds.sds_products"
      :product-codes.sync="sds.product_codes"
      :note.sync="sds.note"
      :admin-note="sds.admin_note"
      :sds-section8-list.sync="sds.sds_section8_list"
      :un-number.sync="sds.sds_section14.un_number"
      :has-prev-sds="hasPrevSds"
      :has-next-sds="hasNextSds"
      :product-form-items.sync="productFormItems"
      :material-form-items.sync="materialFormItems"
      :cas-form-items.sync="casFormItems"
      :can-export-create-simple-count.sync="canExportCreateSimpleCount"
      :can-export-create-simple-count-v3.sync="canExportCreateSimpleCountV3"
      :dynamic-lists="dynamicLists"
      :dynamic-list-result="sds.dynamic_list_result"
      :assistant-log-cross-checks="sds.assistant_log_cross_checks"
      :file-tags="sds.tags"
      :attachments.sync="sds.attachments"
      :departments.sync="sds.departments"
      :company-departments="visibleCompanyDepartmentsByOwnOrRole"
      :active-sds.sync="sds"
      :upload-user="sds.created_user"
      :assignee-users.sync="sds.assignee_users"
      :company-users="users"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="
        (newTags, newDepartments) =>
          doUpdateCompanySds(sds.uuid, sds, newTags, newDepartments)
      "
      @cancelEdit="cancelEdit(sds.uuid)"
      @exportCreateSimple="exportCreateSimple(sds.uuid)"
      @exportCreateSimpleV3="exportCreateSimpleV3(sds.uuid)"
      @openReanalysisSdsModal="openReanalysisSdsModal(sds.uuid)"
      @editDynamicListResult="editDynamicListResult"
      @addDynamicListResult="addDynamicListResult"
      @deleteDynamicListResult="deleteDynamicListResult"
    />
    <DownloadProgress
      :dialog-show="dialogShow"
      @cancelExportCreateSimple="cancelExportCreateSimple"
    />
    <v-dialog v-model="reanalysisSdsModalShow" width="500">
      <v-card>
        <v-card-title>
          <span class="text-h5 mb-2">{{
            $t(sharedMessages.reanalysisRequest)
          }}</span>
        </v-card-title>
        <v-card-text>
          <p class="mb-3">{{ $t(sharedMessages.reanalysisPrompt) }}</p>

          <v-textarea
            v-model="reanalysisSdsComment.comment"
            outlined
            name="input"
            hide-details="auto"
          ></v-textarea>
        </v-card-text>
        <v-card-actions>
          <v-btn color="gray" text @click="closeReanalysisSdsModal">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            :disabled="reanalysisSdsComment.comment === ''"
            color="primary"
            text
            @click="reanalysisSds()"
          >
            {{ $t(sharedMessages.reanalysisRequest) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script lang="ts">
import { computed, defineComponent, onMounted, ref, watch, Ref } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';
import { defineMessages } from '@/lib/i18n';
import { i18n } from '@/plugins/vue-i18n';
import { readUserLocale } from '@/store/main/getters';
import { useUserComposable } from '@/composables/useUser';
import { DynamicList } from '@/interfaces/api/general/dynamicList';
import { usePermissionComposable } from '@/composables/usePermission';
import { FormItem } from '@/interfaces/lib/model';
import { DynamicListResultFilterCriteria } from '@/lib/filterCriteria';
import { Sds, SdsDynamicListResult } from '@/interfaces/model/general/sds';
import { Department } from '@/interfaces/model/general/department';
import { MAX_LIMIT } from '@/lib/constant';
import { NewDynamicList } from '@/lib/constructor/model/general/dynamicList';
import { StatusId } from '@/lib/enum';
import { getPdfDisplayOptions, getStatusList } from '@/lib/formItem';
import { removeLastPdfExtension } from '@/lib/formatter';
import { formatToDate } from '@/utils/datetime';
import router from '@/router';
import { store } from '@/store/index';
import {
  readAssertedCompanyId,
  readAssertedDepartments,
} from '@/store/main/getters';
import {
  dispatchCancelCreateSimpleExportRequest,
  dispatchCreateReanalysisSds,
  dispatchDeleteDynamicListResult,
  dispatchGetCompanySdsesCount,
  dispatchGetDynamicList,
  dispatchGetDynamicListResults,
  dispatchGetDynamicLists,
  dispatchGetExportCreateSimple,
  dispatchGetExportCreateSimpleV3,
  dispatchGetExportDynamicListResults,
  dispatchPostDynamicListResult,
  dispatchPutDynamicListResult,
} from '@/store/main/actionsMain';
import DynamicListResultTable from '@/views/pages/dynamicListDetail/DynamicListResultTable.vue';
import SdsSearchForm from '@/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/dashboard/sdsDrawer/SdsTableDrawer.vue';
import { useSdsComposable, SortState } from '@/composables/useSds';

import { casNumberPattern } from '@/lib/regex';
import DownloadProgress from '@/views/dashboard/DownloadProgress.vue';
import { TagResponse } from '@/interfaces/model/general/tag';
import { useTagComposable } from '@/composables/useTag';
import { useDepartmentComposable } from '@/composables/useDepartment';
import { formatToDateTime } from '@/utils/datetime';
import sharedMessages from '@/lib/shared-messages';

const locale = computed(() => readUserLocale(store));

const $t = i18n.t.bind(i18n);
const pdfDisplayOptions = getPdfDisplayOptions();
const statusList = getStatusList();

const m = defineMessages({
  backToList: '一覧に戻る',
  bulkExport: '一括エクスポート',
  extractionConditionUpdateHistory: '抽出条件更新履歴',
  dateUpdated: '更新日',
  updatedBy: '更新者',
  updatedContent: '更新内容',
});

export default defineComponent({
  components: {
    SdsTableDrawer,
    SdsSearchForm,
    DynamicListResultTable,
    DownloadProgress,
  },
  beforeRouteLeave(to: Route, from: Route, next: NavigationGuardNext): void {
    if (this.isEditing) {
      const isAllowed: boolean = window.confirm(
        $t(sharedMessages.confirmLeave)
      );
      if (isAllowed) {
        next();
      }
    } else {
      next();
    }
  },
  setup() {
    const { hasPermission, PERMISSIONS: P } = usePermissionComposable();

    const nextUpdateDate = () => {
      const japanNow = new Date(
        new Date().toLocaleString('en-US', { timeZone: 'Asia/Tokyo' })
      );

      japanNow.setDate(japanNow.getDate() + 1);
      japanNow.setHours(0, 30, 0, 0);

      const nextUpdateTime = new Date(
        japanNow.toLocaleString('en-US', {
          timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone,
        })
      );

      return formatToDateTime(nextUpdateTime.toISOString());
    };
    const showSdsDetailView = ref<boolean>(false);
    const pdfName = ref<string>('');
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const statusIdList = ref<Array<number>>([...StatusId.values()]);
    const dynamicList = ref<DynamicList>({ ...NewDynamicList });
    const uploadedTotal = ref<number>(0);
    const filteredItemCount = ref<number>(0);
    const lastCount = ref<number>(0);
    const companyFiles = ref<Sds[]>([]);
    const canExportCreateSimpleCount = ref<number>(0);
    const canExportCreateSimpleCountV3 = ref<number>(0);
    const dialogShow = ref<boolean>(false);
    const reanalysisSdsModalShow = ref<boolean>(false);
    const reanalysisSdsComment = ref<{
      comment: string;
      sds_id: string;
    }>({
      comment: '',
      sds_id: '',
    });
    const dynamicLists = ref<Array<DynamicList>>([]);
    const activeSds = ref<Sds>();
    const departments = computed(() => readAssertedDepartments(store));
    const {
      sds,
      sdses,
      total,
      pdfBlob,
      fetchCompanySds,
      fetchCompanySdses,
      fetchSdsPdf,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      updateCompanySds,
    } = useSdsComposable();
    const { users, getCompanyUsers } = useUserComposable();

    const selectableStatusList: Array<StatusId> = StatusId.getDropdownOptions();
    const statusTextList: Array<string> = Array.from(
      new Set(selectableStatusList.map((status) => status.groupId))
    );

    const searchUserText = ref<string>('');
    const searchTagText = ref<string>('');
    const searchDepartmentText = ref<string>('');

    const isDialogVisibleRevisedAtStartDate = ref(false);
    const isDialogVisibleRevisedAtEndDate = ref(false);
    const isDialogVisibleCreatedAtStartDate = ref(false);
    const isDialogVisibleCreatedAtEndDate = ref(false);
    const isDialogVisibleUpdatedAtStartDate = ref(false);
    const isDialogVisibleUpdatedAtEndDate = ref(false);

    const saveDate = (state) => {
      if (state == 1) {
        isDialogVisibleRevisedAtStartDate.value = false;
      }
      if (state == 2) {
        isDialogVisibleRevisedAtEndDate.value = false;
      }
      if (state == 3) {
        isDialogVisibleCreatedAtStartDate.value = false;
      }
      if (state == 4) {
        isDialogVisibleCreatedAtEndDate.value = false;
      }
      if (state == 5) {
        isDialogVisibleUpdatedAtStartDate.value = false;
      }
      if (state == 6) {
        isDialogVisibleUpdatedAtEndDate.value = false;
      }
    };

    const hasFilterCriteria = computed(() => {
      return (
        filterCriteria.value.assigneeUsers.length ||
        filterCriteria.value.tags.length ||
        filterCriteria.value.departments.length ||
        filterCriteria.value.pdfName ||
        filterCriteria.value.productName ||
        filterCriteria.value.cause ||
        filterCriteria.value.note ||
        filterCriteria.value.revisedAtStartDate ||
        filterCriteria.value.revisedAtEndDate ||
        filterCriteria.value.createdAtStartDate ||
        filterCriteria.value.createdAtEndDate ||
        filterCriteria.value.updatedAtStartDate ||
        filterCriteria.value.updatedAtEndDate ||
        filterCriteria.value.isNewSds ||
        filterCriteria.value.isNewChecklist
      );
    });

    const resetFilters = async (): Promise<void> => {
      filterCriteria.value.assigneeUsers = [];
      filterCriteria.value.tags = [];
      filterCriteria.value.departments = [];
      filterCriteria.value.pdfName = '';
      filterCriteria.value.productName = '';
      filterCriteria.value.cause = '';
      filterCriteria.value.note = '';
      filterCriteria.value.revisedAtStartDate = '';
      filterCriteria.value.revisedAtEndDate = '';
      filterCriteria.value.createdAtStartDate = '';
      filterCriteria.value.createdAtEndDate = '';
      filterCriteria.value.updatedAtStartDate = '';
      filterCriteria.value.updatedAtEndDate = '';
      filterCriteria.value.isNewSds = false;
      filterCriteria.value.isNewChecklist = false;
      tempfilterCriteria.value = { ...filterCriteria.value };
      applyFilters();
    };

    const cancelFilters = async (): Promise<void> => {
      isFilterPanelVisible.value = false;
    };

    const { getCompanyDepartments, visibleCompanyDepartmentsByOwnOrRole } =
      useDepartmentComposable();

    const { tags, getCompanyTag } = useTagComposable();

    const isFilterPanelVisible = ref(false);

    const toggleFilterPane = (): void => {
      isFilterPanelVisible.value = !isFilterPanelVisible.value;
    };

    const uploadingToCompletedStatusIdList = ref<Array<number>>([
      ...StatusId.uploadingToCompletedValues(),
    ]);

    const cancelExportCreateSimple = (): void => {
      dispatchCancelCreateSimpleExportRequest(store);
      dialogShow.value = false;
    };

    const openReanalysisSdsModal = (sdsId: string): void => {
      reanalysisSdsModalShow.value = true;
      reanalysisSdsComment.value = {
        comment: '',
        sds_id: sdsId,
      };
    };

    const closeReanalysisSdsModal = (): void => {
      reanalysisSdsModalShow.value = false;
    };

    const reanalysisSds = async (): Promise<void> => {
      const payload = {
        sdsId: reanalysisSdsComment.value.sds_id,
        comment: reanalysisSdsComment.value.comment,
      };
      await dispatchCreateReanalysisSds(store, payload);
      closeReanalysisSdsModal();

      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();

      await doFetchCompanySds(reanalysisSdsComment.value.sds_id);
    };

    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    watch(showSdsDetailView, (next, prev) => {
      if (next === false) {
        activeSds.value = undefined;
      }
    });

    const currentIndex = ref(0);
    const hasPrevSds = computed((): boolean => {
      return currentIndex.value > 0;
    });

    const hasNextSds = computed((): boolean => {
      return currentIndex.value < companyFiles.value.length - 1;
    });

    const showPrevSds = async (): Promise<void> => {
      const index = currentIndex.value - 1;

      showSdsDetail(companyFiles.value[index], index);
    };

    const showNextSds = async (): Promise<void> => {
      const index = currentIndex.value + 1;

      showSdsDetail(companyFiles.value[index], index);
    };

    const resetPagenation = (): void => {
      page.value = 1;
    };

    const resetSearchForm = (): void => {
      keywordList.value = [];
    };

    const showSdsDetail = async (item: Sds, index: number): Promise<void> => {
      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      showSdsDetailView.value = true;
      isLoadingSds.value = true;
      canExportCreateSimpleCount.value = 0;
      canExportCreateSimpleCountV3.value = 0;

      activeSds.value = item;
      currentIndex.value = index;

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sds.value.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sds.value.sds_products) {
        // material_list内のcas_listをcasNumberPatternでマッチングし、1つ以上マッチしたらcanExportCreateSimpleCountV3をインクリメント
        const casList = product.sds_section3.material_list
          .map((x) => x.cas_list)
          .flat()
          .filter((x) => x.cas_number.match(casNumberPattern));
        if (casList.length > 0) {
          canExportCreateSimpleCountV3.value++;
        }

        for (const material of product.sds_section3.material_list) {
          materialFormItems.value.push({
            text: material.material_name,
            value: material.material_name,
          });
          for (const cas of material.cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
            if (cas.cas_number.match(casNumberPattern)) {
              canExportCreateSimpleCount.value++;
            }
          }
        }
      }

      isLoadingSds.value = false;
    };

    const doFetchPdf = async (sdsId: string): Promise<void> => {
      fetchSdsPdf({
        companyId: readAssertedCompanyId(store),
        sdsId: sdsId,
      });
    };

    const doFetchCompanySds = async (sdsId: string): Promise<void> => {
      await fetchCompanySds({
        sdsId: sdsId,
        companyId: readAssertedCompanyId(store),
      });
    };

    const doFetchCompanySdses = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdses({
        companyId: readAssertedCompanyId(store),
        data: {
          limit: limit.value,
          page: page.value - 1,
          keyword_list: keywordList.value,
          status_id_list: statusIdList.value,
          has_product: true,
          has_section1: false,
          has_section2: false,
          has_section3: true,
          has_section8: false,
          has_section8_acgih: false,
          has_section8_jsoh: false,
          has_section8_dnel_dmel: false,
          has_section9: false,
          has_section14: false,
          has_section15: false,
          has_assistant_log_cannot_analysis: false,
        },
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdsesCountWithCondition({
        companyId: readAssertedCompanyId(store),
        data: {
          keyword_list: keywordList.value,
          status_id_list: statusIdList.value,
        },
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCount = async (): Promise<void> => {
      isLoadingSdses.value = true;

      await fetchCompanySdsesCount({
        companyId: readAssertedCompanyId(store),
        data: {
          keyword_list: keywordList.value,
        },
      });

      isLoadingSdses.value = false;
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: Sds,
      tags: TagResponse[],
      departments: Department[]
    ): Promise<void> => {
      await updateCompanySds(
        readAssertedCompanyId(store),
        sdsId,
        data,
        departments,
        tags,
        store.state.main.userProfile
      );
      await doFetchCompanySds(data.uuid);
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
      await fetchDynamicListResults();
    };

    const downloadExportData = (): void => {
      const params = new URLSearchParams(location.href.split('?')[1]);
      const isExport = params.get('export');

      if (isExport) {
        const link = document.createElement('a');
        const bucket = params.get('bucket');
        const companyId = params.get('companyId');
        const filename = params.get('filename');
        const query = {
          'X-Goog-Algorithm': params.get('X-Goog-Algorithm') ?? '',
          'X-Goog-Credential': params.get('X-Goog-Credential') ?? '',
          'X-Goog-Date': params.get('X-Goog-Date') ?? '',
          'X-Goog-Expires': params.get('X-Goog-Expires') ?? '',
          'X-Goog-SignedHeaders': params.get('X-Goog-SignedHeaders') ?? '',
          'X-Goog-Signature': params.get('X-Goog-Signature') ?? '',
        };
        const urlSearchParam = new URLSearchParams(query).toString();
        const url = `https://storage.googleapis.com/${bucket}/export/${companyId}/${filename}?${urlSearchParam}`;
        link.href = url;
        link.download = 'SDS一覧.xlsx';
        link.click();
      }
    };

    const cancelEdit = async (sdsId: string): Promise<void> => {
      isLoadingSds.value = true;

      await doFetchCompanySds(sdsId);

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sds.value.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sds.value.sds_products) {
        for (const material of product.sds_section3.material_list) {
          materialFormItems.value.push({
            text: material.material_name,
            value: material.material_name,
          });
          for (const cas of material.cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
          }
        }
      }

      isLoadingSds.value = false;
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = $t(sharedMessages.confirmLeave);
      }
    };

    const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: readAssertedCompanyId(store),
        data: {
          keyword_list: keywordList.value,
          status_id_list: uploadingToCompletedStatusIdList.value,
        },
      });
      if (res) {
        uploadedTotal.value = res.data.total;
      }
    };

    const fetchDynamicList = async () => {
      const res = await dispatchGetDynamicList(store, {
        dynamicListId: Number(router.currentRoute.params.id),
      });
      if (res && res.data) {
        dynamicList.value = res.data;
        lastCount.value = res.data.last_count;
      }
    };

    const findDynamicListNote = (dynamicListId, dynamicListResult): string => {
      const note =
        dynamicListResult.find((x) => x.dynamic_list_id === dynamicListId)
          .note ?? '';
      return note;
    };

    const fetchDynamicListResults = async (): Promise<void> => {
      isLoadingSdses.value = true;
      companyFiles.value.splice(0);

      const res = await dispatchGetDynamicListResults(store, {
        dynamicListId: Number(router.currentRoute.params.id),
        data: {
          sortState: sortState.value,
          keyword_list: keywordList.value,
          pdf_name: filterCriteria.value.pdfName,
          product_name: filterCriteria.value.productName,
          note: filterCriteria.value.note,
          cause: filterCriteria.value.cause,
          revised_at_start_date: filterCriteria.value.revisedAtStartDate,
          revised_at_end_date: filterCriteria.value.revisedAtEndDate,
          created_at_start_date: filterCriteria.value.createdAtStartDate,
          created_at_end_date: filterCriteria.value.createdAtEndDate,
          updated_at_start_date: filterCriteria.value.updatedAtStartDate,
          updated_at_end_date: filterCriteria.value.updatedAtEndDate,
          user_id_list: filterCriteria.value.assigneeUsers.length
            ? filterCriteria.value.assigneeUsers
            : [],
          tag_id_list: filterCriteria.value.tags.length
            ? filterCriteria.value.tags.map((tag) => tag.id)
            : [],
          department_id_list: filterCriteria.value.departments.map(
            (d) => d.uuid
          ),
          is_new_checklist: filterCriteria.value.isNewChecklist,
          is_new_sds: filterCriteria.value.isNewSds,
        },
      });
      if (res) {
        total.value = res.data.total;
        filteredItemCount.value = res.data.length;
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.map((x) => {
            return {
              id: x.id,
              dynamic_list_id: x.dynamic_list_id,
              uuid: x.sds.uuid,
              name: x.sds.name,
              note: findDynamicListNote(
                x.dynamic_list_id,
                x.sds.dynamic_list_result
              ),
              cause: x.cause,
              created_user: x.sds.created_user,
              assignee_users: x.sds.assignee_users,
              departments: x.sds.departments,
              sds_products: x.sds.sds_products,
              revised_at: x.sds.revised_at,
              created_at: x.created_at,
              upload_at: x.sds.created_at,
              updated_at: x.updated_at,
              tags: x.sds.tags,
              is_new_checklist: x.is_new_checklist,
              is_new_sds: x.is_new_sds,
            };
          })
        );
      }

      isLoadingSdses.value = false;
    };

    const removeAssigneeUserId = async (index: string): Promise<void> => {
      filterCriteria.value.assigneeUsers =
        filterCriteria.value.assigneeUsers.filter((value) => value !== index);
      tempfilterCriteria.value.assigneeUsers = [
        ...filterCriteria.value.assigneeUsers,
      ];
      applyFilters();
    };

    const removeTagsId = async (index: number): Promise<void> => {
      filterCriteria.value.tags = filterCriteria.value.tags.filter(
        (value) => value.id !== index
      );
      tempfilterCriteria.value.tags = [...filterCriteria.value.tags];
      applyFilters();
    };

    const removeDepartmentId = async (uuid: string): Promise<void> => {
      filterCriteria.value.departments =
        filterCriteria.value.departments.filter((d) => d.uuid !== uuid);
      tempfilterCriteria.value.departments = [
        ...filterCriteria.value.departments,
      ];
      applyFilters();
    };

    const removePdfName = async (): Promise<void> => {
      filterCriteria.value.pdfName = '';
      tempfilterCriteria.value.pdfName = '';
      applyFilters();
    };

    const removeProductName = async (): Promise<void> => {
      filterCriteria.value.productName = '';
      tempfilterCriteria.value.productName = '';
      applyFilters();
    };

    const removeCause = async (): Promise<void> => {
      filterCriteria.value.cause = '';
      tempfilterCriteria.value.cause = '';
      applyFilters();
    };

    const removeNote = async (): Promise<void> => {
      filterCriteria.value.note = '';
      tempfilterCriteria.value.note = '';
      applyFilters();
    };

    const removeRevisedAtStartDate = async (): Promise<void> => {
      filterCriteria.value.revisedAtStartDate = '';
      tempfilterCriteria.value.revisedAtStartDate = '';
      applyFilters();
    };

    const removeRevisedAtEndDate = async (): Promise<void> => {
      filterCriteria.value.revisedAtEndDate = '';
      tempfilterCriteria.value.revisedAtEndDate = '';
      applyFilters();
    };

    const removeCreatedAtStartDate = async (): Promise<void> => {
      filterCriteria.value.createdAtStartDate = '';
      tempfilterCriteria.value.createdAtStartDate = '';
      applyFilters();
    };

    const removeCreatedAtEndDate = async (): Promise<void> => {
      filterCriteria.value.createdAtEndDate = '';
      tempfilterCriteria.value.createdAtEndDate = '';
      applyFilters();
    };

    const removeUpdatedAtStartDate = async (): Promise<void> => {
      filterCriteria.value.updatedAtStartDate = '';
      tempfilterCriteria.value.updatedAtStartDate = '';
      applyFilters();
    };

    const removeUpdatedAtEndDate = async (): Promise<void> => {
      filterCriteria.value.updatedAtEndDate = '';
      tempfilterCriteria.value.updatedAtEndDate = '';
      applyFilters();
    };

    const removeIsNewSds = async (): Promise<void> => {
      filterCriteria.value.isNewSds = false;
      tempfilterCriteria.value.isNewSds = false;
      applyFilters();
    };

    const removeIsNewChecklist = async (): Promise<void> => {
      filterCriteria.value.isNewChecklist = false;
      tempfilterCriteria.value.isNewChecklist = false;
      applyFilters();
    };

    const applyFilters = async (): Promise<void> => {
      resetPagenation();
      fetchDynamicListResults();
    };

    const setFilters = async (): Promise<void> => {
      filterCriteria.value = { ...tempfilterCriteria.value };
      toggleFilterPane();
      applyFilters();
    };

    const exportDynamicListResults = async (): Promise<void> => {
      const dynamicListId = Number(router.currentRoute.params.id);
      const res = await dispatchGetExportDynamicListResults(store, {
        dynamicListId: dynamicListId,
      });
      if (res) {
        const blob = new Blob([res.data], {
          type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        });
        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = `export_link_${dynamicListId}.xlsx`;
        link.click();
        URL.revokeObjectURL(link.href);
      }
    };

    const fetchDynamicLists = async () => {
      dynamicLists.value.splice(0);

      const res = await dispatchGetDynamicLists(store, {
        page: page.value - 1,
        limit: MAX_LIMIT,
        showAll: false,
      });
      if (res && res.data) {
        dynamicLists.value = [...res.data.items];
      }
    };

    const exportCreateSimple = async (sdsId: string): Promise<void> => {
      try {
        dialogShow.value = true;

        const res = await dispatchGetExportCreateSimple(store, {
          sdsId: sdsId,
        });
        if (res) {
          const blob = new Blob([res.data], {
            type: 'application/zip',
          });

          const exportSds = companyFiles.value.find((x) => x.uuid === sdsId);
          if (exportSds) {
            const link = document.createElement('a');

            const fileName = removeLastPdfExtension(exportSds.name);
            const now = new Date();

            // 日本のタイムゾーンに変換
            const japanTime = new Intl.DateTimeFormat(locale, {
              timeZone: 'Asia/Tokyo',
              year: 'numeric',
              month: '2-digit',
              day: '2-digit',
              hour: '2-digit',
              minute: '2-digit',
              second: '2-digit',
            }).format(now);
            // YYYY-MM-DD HH:mm:ss 形式に整形
            const timestampString = japanTime
              .replace(/\//g, '-')
              .replace(/\s/, ' ')
              .replace(/:/g, '');

            link.href = URL.createObjectURL(blob);
            link.download = `${fileName}_${timestampString}_CREATE SIMPLE v2.5.1.zip`;
            link.click();
            URL.revokeObjectURL(link.href);
          }
        }
      } catch (error) {
        console.log(error);
      } finally {
        dialogShow.value = false;
      }
    };

    const exportCreateSimpleV3 = async (sdsId: string): Promise<void> => {
      try {
        dialogShow.value = true;

        const res = await dispatchGetExportCreateSimpleV3(store, {
          sdsId: sdsId,
        });
        if (res) {
          const blob = new Blob([res.data], {
            type: 'application/zip',
          });

          const exportSds = companyFiles.value.find((x) => x.uuid === sdsId);
          if (exportSds) {
            const link = document.createElement('a');

            const fileName = removeLastPdfExtension(exportSds.name);
            const now = new Date();

            // 日本のタイムゾーンに変換
            const japanTime = new Intl.DateTimeFormat(locale, {
              timeZone: 'Asia/Tokyo',
              year: 'numeric',
              month: '2-digit',
              day: '2-digit',
              hour: '2-digit',
              minute: '2-digit',
              second: '2-digit',
            }).format(now);
            // YYYY-MM-DD HH:mm:ss 形式に整形
            const timestampString = japanTime
              .replace(/\//g, '-')
              .replace(/\s/, ' ')
              .replace(/:/g, '');

            link.href = URL.createObjectURL(blob);
            link.download = `${fileName}_${timestampString}_CREATE SIMPLE v3.1.1.zip`;
            link.click();
            URL.revokeObjectURL(link.href);
          }
        }
      } catch (error) {
        console.log(error);
      } finally {
        dialogShow.value = false;
      }
    };

    const editDynamicListResult = async (
      sdsId: string,
      dynamicListId: number,
      dynamicListResult: SdsDynamicListResult
    ): Promise<void> => {
      try {
        const res = await dispatchPutDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
          dynamicListResult: dynamicListResult,
        });
        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const addDynamicListResult = async (
      sdsId: string,
      dynamicListId: number
    ): Promise<void> => {
      try {
        const res = await dispatchPostDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
        });
        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const deleteDynamicListResult = async (
      sdsId: string,
      dynamicListId: number
    ): Promise<void> => {
      try {
        const res = await dispatchDeleteDynamicListResult(store, {
          sdsId: sdsId,
          dynamicListId: dynamicListId,
        });
        if (res) {
          await doFetchCompanySds(sdsId);
        }
      } catch (error) {
        console.log(error);
      }
    };

    const filterCriteria: Ref<DynamicListResultFilterCriteria> = ref({
      assigneeUsers: [], // Add a filter for the assignee user
      tags: [], //Add a filter for the tags
      departments: [], // Add a filter for the department
      cause: '',
      revisedAtStartDate: '',
      revisedAtEndDate: '',
      createdAtStartDate: '',
      createdAtEndDate: '',
      updatedAtStartDate: '',
      updatedAtEndDate: '',
      isNewChecklist: false,
      isNewSds: false,
    });

    const tempfilterCriteria: Ref<DynamicListResultFilterCriteria> = ref({
      assigneeUsers: [], // Add a filter for the assignee user
      tags: [], //Add a filter for the tags
      departments: [], // Add a filter for the department
      cause: '',
      revisedAtStartDate: '',
      revisedAtEndDate: '',
      createdAtStartDate: '',
      createdAtEndDate: '',
      updatedAtStartDate: '',
      updatedAtEndDate: '',
      isNewChecklist: false,
      isNewSds: false,
    });

    const isUserSelected = (item) => {
      return filterCriteria.value.assigneeUsers.some(
        (user) => user === item.uuid
      );
    };

    const isTagSelected = (item) => {
      return filterCriteria.value.tags.some((tag) => tag.id === item.id);
    };

    const sortState = ref<SortState>({
      name: 'none',
      revised_at: 'none',
      updated_at: 'none',
      created_at: 'none',
    });

    const getFullName = (userId: string): string => {
      const user = users.value.find((user) => user.uuid === userId);
      return user
        ? `${user.last_name || 'Unknown'} ${user.first_name || ''}`
        : '';
    };

    const onClickProductName = (name: string): void => {
      filterCriteria.value.productName = name;
      applyFilters();
    };

    const onClickDepartment = (department: Department): void => {
      if (
        !filterCriteria.value.departments.some(
          (item: Department) => item.uuid === department.uuid
        )
      ) {
        filterCriteria.value.departments.push(department);
        applyFilters();
      }
    };

    const onClickTag = (tag: TagResponse): void => {
      if (
        !filterCriteria.value.tags.some(
          (item: TagResponse) => item.id === tag.id
        )
      ) {
        filterCriteria.value.tags.push(tag);
        applyFilters();
      }
    };

    const toggleSort = (column: string): void => {
      if (sortState.value[column] === 'none') {
        sortState.value[column] = 'asc';
      } else if (sortState.value[column] === 'asc') {
        sortState.value[column] = 'desc';
      } else {
        sortState.value[column] = 'none';
      }
      Object.keys(sortState.value).forEach((key) => {
        if (key !== column) {
          sortState.value[key] = 'none';
        }
      });

      fetchDynamicListResults();
    };

    const filteredUsers = computed(() => {
      const usersWithFullName = users.value.map((user) => ({
        ...user,
        full_name:
          `${user.last_name} ${user.middle_name} ${user.first_name}`.toLowerCase(),
      }));

      if (searchUserText.value === '') {
        return usersWithFullName;
      }

      return usersWithFullName.filter((user) => {
        return user.full_name.includes(searchUserText.value.toLowerCase());
      });
    });

    const assigneeUsersLabel = computed(() => {
      return tempfilterCriteria.value.assigneeUsers.length === 0
        ? $t(sharedMessages.selectPlease)
        : '';
    });
    const tagsLabel = computed(() => {
      return tempfilterCriteria.value.tags.length === 0
        ? $t(sharedMessages.selectPlease)
        : '';
    });
    const departmentsLabel = computed(() => {
      return tempfilterCriteria.value.departments.length === 0
        ? $t(sharedMessages.selectPlease)
        : '';
    });

    const filteredTags = computed(() => {
      if (searchTagText.value === '') {
        return tags.value;
      }
      return tags.value.filter((item) => {
        const tag_name = `${item.name}`.toLowerCase();
        return tag_name.includes(searchTagText.value.toLowerCase());
      });
    });

    const filteredDepartments = computed(() => {
      if (searchDepartmentText.value === '') {
        return departments.value;
      }
      return departments.value.filter((item) => {
        const departments_name = `${item.name}`.toLowerCase();
        return departments_name.includes(
          searchDepartmentText.value.toLowerCase()
        );
      });
    });

    onMounted(async (): Promise<void> => {
      downloadExportData();
      window.onbeforeunload = confirmSave;
      await getCompanyTag();
      await getCompanyUsers();
      await getCompanyDepartments();

      if (router.currentRoute.query.uuid) {
        const name = router.currentRoute.query.name as string;
        keywordList.value.push(name);

        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();
        await fetchDynamicLists();

        currentIndex.value = companyFiles.value.findIndex(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        const item = companyFiles.value.find(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        if (item) {
          await showSdsDetail(item, companyFiles.value.indexOf(item));
        }
      } else {
        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();
        await fetchDynamicLists();
      }
    });

    return {
      sortState,
      toggleSort,
      applyFilters,
      resetFilters,
      cancelFilters,
      setFilters,
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      page,
      filterCriteria,
      tempfilterCriteria,
      toggleFilterPane,
      isDialogVisibleRevisedAtStartDate,
      isDialogVisibleRevisedAtEndDate,
      isDialogVisibleCreatedAtStartDate,
      isDialogVisibleCreatedAtEndDate,
      isDialogVisibleUpdatedAtStartDate,
      isDialogVisibleUpdatedAtEndDate,
      saveDate,
      isFilterPanelVisible,
      statusList,
      pdfDisplayOptions,
      sds,
      sdses,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      showSdsDetailView,
      productFormItems,
      materialFormItems,
      casFormItems,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showSdsDetail,
      doUpdateCompanySds,
      cancelEdit,
      resetPagenation,
      resetSearchForm,
      doFetchCompanySdses,
      doFetchCompanySdsesCount,
      doFetchCompanySdsesCountWithCondition,
      doFetchCompanySds,
      doFetchPdf,
      downloadExportData,
      fetchCompanySdsesCountWithAll,
      fetchDynamicList,
      fetchDynamicListResults,
      dynamicList,
      formatToDate,
      exportDynamicListResults,
      uploadedTotal,
      filteredItemCount,
      lastCount,
      companyFiles,
      nextUpdateDate,
      exportCreateSimple,
      exportCreateSimpleV3,
      dialogShow,
      cancelExportCreateSimple,
      canExportCreateSimpleCount,
      canExportCreateSimpleCountV3,
      reanalysisSdsModalShow,
      openReanalysisSdsModal,
      closeReanalysisSdsModal,
      reanalysisSds,
      reanalysisSdsComment,
      dynamicLists,
      fetchDynamicLists,
      editDynamicListResult,
      addDynamicListResult,
      deleteDynamicListResult,
      activeSds,
      hasPermission,
      departments,
      findDynamicListNote,
      statusTextList,
      isUserSelected,
      isTagSelected,
      hasFilterCriteria,
      removeAssigneeUserId,
      removeTagsId,
      removeDepartmentId,
      removePdfName,
      removeProductName,
      removeCause,
      removeNote,
      removeRevisedAtStartDate,
      removeRevisedAtEndDate,
      removeCreatedAtStartDate,
      removeCreatedAtEndDate,
      removeUpdatedAtStartDate,
      removeUpdatedAtEndDate,
      removeIsNewSds,
      removeIsNewChecklist,
      getFullName,
      searchUserText,
      searchTagText,
      searchDepartmentText,
      filteredUsers,
      filteredTags,
      filteredDepartments,
      onClickProductName,
      onClickDepartment,
      onClickTag,
      assigneeUsersLabel,
      tagsLabel,
      departmentsLabel,
      StatusId,
      P,
      visibleCompanyDepartmentsByOwnOrRole,
      sharedMessages,
      m,
      locale,
      users,
    };
  },
});
</script>
<style lang="scss" scoped>
.transparent-table {
  background: transparent !important;
  box-shadow: none !important;
  width: 100%;
}

.v-data-table__wrapper {
  overflow-x: auto;
}

.transparent-table td,
.transparent-table th {
  padding: 10px !important; // 上下のpaddingを調整
}

.font-bold {
  font-weight: 900;
}

.font-middle {
  font-weight: 600;
}

.description-text {
  white-space: pre-line;
}

ul.checklist-info {
  padding: 0;
  margin-top: 10px;
  margin-left: 45px;
}

.checklist-info li {
  font-size: 12px;
  list-style-type: disc;
}

.update-history-title {
  font-size: 16px;
  font-weight: bold;
  color: #333;
  border-bottom: 2px solid #ddd;
  padding-bottom: 10px;
}

.update-item {
  display: flex;
  color: #333;
  border-bottom: 2px solid #ddd;
  font-size: 14px;
  padding: 5px 0;
}

.update-header {
  color: #2c3e50;
  text-align: left;
  flex-shrink: 0;
  width: 350px;
  margin-right: 20px;
}

.version-name {
  font-weight: bold;
  display: block;
  word-wrap: break-word;
  overflow-wrap: break-word;
}

.update-details {
  display: flex;
  flex-direction: column;
  flex-grow: 1;
  min-width: 0;
}

.update-date {
  margin-right: 15px;
}

.update-content {
  white-space: normal;
  word-wrap: break-word;
  word-break: break-word;
  line-height: 1.6;
  margin-bottom: 0;
}

.v-text-field__details {
  min-height: 0 !important;
  padding: 0 !important;
  margin: 0 !important;
}
</style>
