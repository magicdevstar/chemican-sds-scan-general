export interface FormItem {
  value: number | string | boolean;
  text: string;
  tooltip?: string;
  header?: string;
  disabled?: boolean;
}

export interface Status {
  value: number;
  groupId: string;
  state: string;
}

export type StateItem = {
  value: string | number;
  title: string;
  disabled?: boolean;
};
