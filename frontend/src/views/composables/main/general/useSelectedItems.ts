/**
 * ユーザーがリストから何かしらを選択するときに利用するcomposableです。
 * compare: 選択状態をtoggleする際にすでに選択されているかのチェックを行う関数です。
 */

import { Ref, ref } from 'vue';

type UseSelectedItemsComposable<T> = [
  Ref<T[]>,
  (targetItem: T) => void,
  (checked: boolean, items: T[]) => void,
  () => void
]

export const useSelectedItemsComposable = <T>(compare: (item1: T, item2: T) =>  boolean): UseSelectedItemsComposable<T> => {
  const selectedItems = ref<T[]>([]) as Ref<T[]>;

  const toggleSelectedItem = (targetItem: T) => {
    const isSelected = selectedItems.value.some(item => compare(item as T, targetItem));

    if (isSelected) {
      selectedItems.value = selectedItems.value.filter(item => !compare(item as T, targetItem));
    } else {
      selectedItems.value = [...selectedItems.value, targetItem];
    }
  };

  const toggleAllSelectedItem = (checked: boolean, items: T[]) => {
    if (checked) {
      selectedItems.value =  Array.from(new Set([...selectedItems.value, ...items]));;
    } else {
      const excludedUuids = selectedItems.value.filter(targetItem => !items.some(item => compare(item as T, targetItem)));

      selectedItems.value = excludedUuids;
    }
  };

  const resetSelectedItem = () => {
    selectedItems.value = [];
  };

  return [
    selectedItems,
    toggleSelectedItem,
    toggleAllSelectedItem,
    resetSelectedItem
  ];
};