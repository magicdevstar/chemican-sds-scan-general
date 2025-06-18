export const groupingRules: Record<string, { editEntities: string[] }> = {
  section1_manufacturer: {
    editEntities: ['section1_manufacturer'],
  },
  section1_importer: {
    editEntities: ['section1_importer'],
  },
  section3_material: {
    editEntities: ['section3_material', 'section3_cas'],
  },
  section8_acgih_material: {
    editEntities: ['section8_acgih_material', 'section8_acgih_cas'],
  },
  section8_dnel_dmel_material: {
    editEntities: ['section8_dnel_dmel_material', 'section8_dnel_dmel_cas'],
  },
  section8_jsoh_material: {
    editEntities: ['section8_jsoh_material', 'section8_jsoh_cas'],
  },
  section15: {
    editEntities: ['section15'],
  },
};

export const groupingDeleteEntities: string[] = [
  'section8_acgih',
  'section8_dnel_dmel',
  'section8_jsoh',
  'sds_section9_boiling_point',
  'sds_section9_flash_point',
];

export const ignoreDeleteEntities: string[] = ['section2_label'];
