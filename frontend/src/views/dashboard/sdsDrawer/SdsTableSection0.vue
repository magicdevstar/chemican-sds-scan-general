<template>
  <v-form
    ref="form"
    v-model="isValid"
    class="sds-table-section0"
    @input="updateIsValid"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">{{ $t(m.creationDate) }}</td>
          <td v-if="!isEditing">
            <div>{{ !!publishedAt ? formatToDate(publishedAt) : '' }}</div>
          </td>
          <td v-else>
            <v-dialog
              ref="dialog"
              v-model="modalPublishedAt"
              :label="$t(m.creationDate)"
              width="290px"
            >
              <template #activator="{ on, attrs }">
                <v-text-field
                  :value="publishedAt ? formatToDate(publishedAt) : ''"
                  :label="$t(m.creationDate)"
                  prepend-icon="mdi-calendar"
                  readonly
                  clearable
                  v-bind="attrs"
                  @click:clear="updatePublishedAt(null)"
                  v-on="on"
                ></v-text-field>
              </template>
              <v-date-picker
                :value="publishedAt"
                locale="ja"
                scrollable
                @input="updatePublishedAt"
              >
                <v-spacer></v-spacer>
                <v-btn text color="primary" @click="closeDatePicker">{{
                  $t(sharedMessages.ok)
                }}</v-btn>
              </v-date-picker>
            </v-dialog>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(sharedMessages.sdsRevisedAt) }}
          </td>
          <td v-if="!isEditing">
            <div>{{ !!revisedAt ? formatToDate(revisedAt) : '' }}</div>
          </td>
          <td v-else>
            <v-dialog
              ref="dialog"
              v-model="modalRevisedAt"
              :label="$t(sharedMessages.sdsRevisedAt)"
              width="290px"
            >
              <template #activator="{ on, attrs }">
                <v-text-field
                  :value="revisedAt ? formatToDate(revisedAt) : ''"
                  :label="$t(sharedMessages.sdsRevisedAt)"
                  prepend-icon="mdi-calendar"
                  readonly
                  clearable
                  v-bind="attrs"
                  @click:clear="updateRevisedAt(null)"
                  v-on="on"
                ></v-text-field>
              </template>
              <v-date-picker
                :value="revisedAt"
                locale="ja"
                scrollable
                @input="updateRevisedAt"
              >
                <v-spacer></v-spacer>
                <v-btn text color="primary" @click="closeDatePicker">{{
                  $t(sharedMessages.ok)
                }}</v-btn>
              </v-date-picker>
            </v-dialog>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">
            {{ $t(m.productInformation) }}
          </td>
          <td>
            <v-combobox
              :value="selectedItem"
              :items="productFormItems"
              :disabled="!products.length"
              :label="$t(sharedMessages.productNameChange)"
              :rules="[hasNoNullTextItem]"
              @input="updateProductIndex"
              @update:search-input="updateProductName($event, productIndex)"
            >
              <template #append-outer>
                <v-btn
                  v-if="isEditing && products.length > 1"
                  rounded
                  outlined
                  color="error"
                  @click="openDeleteProductModal"
                >
                  <v-icon>mdi-delete</v-icon>
                </v-btn>
              </template>
            </v-combobox>
            <v-btn
              v-if="isEditing"
              block
              outlined
              color="primary"
              @click="addProduct"
            >
              <v-icon> mdi-plus </v-icon>
              {{ $t(m.addProduct) }}
            </v-btn>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && modalDeleteProduct"
      v-model="modalDeleteProduct"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          {{ $t(sharedMessages.deleteProduct) }}
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          {{ $t(sharedMessages.deleteWarning) }}<br />
          <p>{{ $t(sharedMessages.dataToDelete) }}</p>
          {{ $t(sharedMessages.productName) }}: {{ products[productIndex].name
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="gray" text @click="closeDeleteProductModal">
            {{ $t(sharedMessages.cancel) }}
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="deleteProduct(), closeDeleteProductModal()"
          >
            {{ $t(sharedMessages.delete) }}
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { computed, onMounted, PropType, ref } from 'vue';
import { hasNoNullTextItem } from '@/lib/rule';
import { formatToDate, now } from '@/utils/datetime';
import { FormItem } from '@/interfaces/lib/model';
import { SdsProduct } from '@/interfaces/model/general/sds';
import { VForm } from 'vuetify/lib/components';
import { defineMessages } from '@/lib/i18n';
import { Section2GHSItemId } from '@/lib/enum';
import sharedMessages from '@/lib/shared-messages';
import { i18n } from '@/plugins/vue-i18n';

const $t = i18n.t.bind(i18n);

const m = defineMessages({
  creationDate: 'SDS作成日',
  productInformation: '製品情報',
  addProduct: '製品を追加する',
  inputProductName: '製品名を入力してください',
  noDataText: '製品が未入力です',
});

const props = defineProps({
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
  },
  statusId: {
    type: Number,
    default: null,
  },
  createdAt: {
    type: String,
    default: null,
  },
  publishedAt: {
    type: String as PropType<string | null>,
    default: null,
  },
  revisedAt: {
    type: String as PropType<string | null>,
    default: null,
  },
  note: {
    type: String,
    default: '',
  },
  adminNote: {
    type: String,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
});

const selectedItem = computed((): FormItem => {
  if (props.productFormItems.length == 0) {
    return { text: String($t(m.noDataText)), value: 0, disabled: true };
  }
  return props.productFormItems[props.productIndex];
});
const isValid = ref<boolean>(false);
const form = ref<InstanceType<typeof VForm> | null>(null);
const modalPublishedAt = ref<boolean>(false);
const modalRevisedAt = ref<boolean>(false);
const modalDeleteProduct = ref<boolean>(false);

const closeDatePicker = (): void => {
  modalPublishedAt.value = false;
  modalRevisedAt.value = false;
};

const openDeleteProductModal = (): void => {
  modalDeleteProduct.value = true;
};

const closeDeleteProductModal = (): void => {
  modalDeleteProduct.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:publishedAt', data: string | null): void;
  (e: 'update:revisedAt', data: string | null): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
  (e: 'update:productIndex', data: number): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updatePublishedAt = (e: string | null) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: string | null) => {
  emits('update:revisedAt', e);
};

const updateProductIndex = (e: FormItem) => {
  emits('update:productIndex', e.value as number);
};

const deleteProduct = (): void => {
  const updatedData = [...props.products];
  updatedData[props.productIndex].deleted_at = now().toString();
  updatedData[props.productIndex].sds_section2_label.deleted_at =
    now().toString();
  for (const x of updatedData[props.productIndex].sds_section1_manufacturers) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[props.productIndex].sds_section1_importers) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[props.productIndex].sds_section2_list) {
    x.deleted_at = now().toString();
    for (const y of x.sds_section2_hazard_list) {
      y.deleted_at = now().toString();
    }
  }
  updatedData[props.productIndex].sds_section3.deleted_at = now().toString();
  for (const x of updatedData[props.productIndex].sds_section3.material_list) {
    x.deleted_at = now().toString();
    for (const y of x.cas_list) {
      y.deleted_at = now().toString();
    }
  }
  for (const x of updatedData[props.productIndex].sds_section3.impurity_list) {
    x.deleted_at = now().toString();
    for (const y of x.cas_list) {
      y.deleted_at = now().toString();
    }
  }
  for (const x of updatedData[props.productIndex].sds_section8_acgih_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[props.productIndex].sds_section8_jsoh_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[props.productIndex].sds_section8_dnel_dmel_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }
  for (const x of updatedData[props.productIndex].sds_section9_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[props.productIndex]
    .sds_section9_flash_point_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[props.productIndex]
    .sds_section9_boiling_point_list) {
    x.deleted_at = now().toString();
  }
  for (const x of updatedData[props.productIndex].sds_section15_list) {
    x.deleted_at = now().toString();
    for (const y of x.material_list) {
      y.deleted_at = now().toString();
      for (const z of y.cas_list) {
        z.deleted_at = now().toString();
      }
    }
  }

  const formItems = updatedData.map((x, idx) => {
    return {
      text: `${x.name}`,
      value: idx,
      disabled: props.productIndex == idx ? true : false,
    };
  });

  emits('update:productFormItems', formItems);

  emits('update:productIndex', props.productIndex == 0 ? 1 : 0);
};

const updateProductName = (e: string, index: number) => {
  if (!props.products.length) {
    return;
  }
  const updatedData = [...props.products];
  updatedData[index].name = e;
  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });
  emits('update:productFormItems', formItems);
};

const addProduct = (): void => {
  const updatedData = [...props.products];

  updatedData.push({
    id: 0,
    name: String($t(m.inputProductName)),
    sds_id: '',
    sds_section2_label: {
      id: 0,
      sds_id: '',
      sds_product_id: 0,
      bomb: false,
      fire: false,
      fire_circle: false,
      gas: false,
      toxic: false,
      corrosion: false,
      exclamation: false,
      health: false,
      environment: false,
      signal_words: 'なし',
      created_at: '2022-10-03T06:40:48.580289',
      updated_at: '2022-10-03T06:40:48.580289',
      deleted_at: null,
    },
    sds_section2_list: Section2GHSItemId.values().map((x) => {
      return {
        id: 0,
        sds_id: '',
        sds_product_id: 0,
        item_id: x.value,
        category_id: 0,
        sds_section2_hazard_list: [],
        created_at: '',
        updated_at: '',
        deleted_at: null,
      };
    }),
    sds_section3: {
      id: 0,
      sds_id: '',
      sds_product_id: 0,
      composition_id: 0,
      synonyms: [],
      aliases: [],
      chemical_properties: [],
      material_list: [],
      impurity_list: [],
      created_at: '',
      updated_at: '',
      deleted_at: null,
    },
    sds_section1_manufacturers: [],
    sds_section1_importers: [],
    sds_section9_list: [],
    sds_section9_boiling_point_list: [],
    sds_section9_flash_point_list: [],
    sds_section8_dnel_dmel_list: [],
    sds_section8_jsoh_list: [],
    sds_section8_acgih_list: [],
    sds_section15_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });
  emits('update:productFormItems', formItems);

  emits('update:productIndex', formItems.length - 1);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
