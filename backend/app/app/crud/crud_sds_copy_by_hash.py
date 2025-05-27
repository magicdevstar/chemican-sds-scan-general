from typing import List, Optional, Any,TypeVar, Dict
import uuid

from sqlalchemy.orm import Session
from app import crud, schemas

from app.crud.base import CRUDBase
from app.models import (
    Sds, SdsProduct, SdsSection1Manufacturer, SdsSection1Importer,
    SdsSection2, SdsSection2Hazard, SdsSection2Label,
    SdsSection3, SdsSection3Material, SdsSection3Cas,
    SdsSection3ImpurityMaterial, SdsSection3ImpurityCas,
    SdsSection8, SdsSection8ACGIH, SdsSection8ACGIHMaterial, SdsSection8ACGIHCas,
    SdsSection8JSOH, SdsSection8JSOHMaterial, SdsSection8JSOHCas,
    SdsSection8DNELDMEL, SdsSection8DNELDMELMaterial, SdsSection8DNELDMELCas,
    SdsSection9, SdsSection9BoilingPoint, SdsSection9FlashPoint,
    SdsSection14, SdsSection15, SdsSection15Material, SdsSection15Cas,
    SdsType, SdsProductCode
)

from app.models.sds_section_updated_by_ai import SdsSectionUpdatedByAi

ModelType = TypeVar("ModelType", bound=Sds)

class CRUDSdsCopyByHash(CRUDBase[Sds, Any, Any]):
    """
    CRUD operations for SDS deep copy functionality.
    
    This class provides functions to load and copy SDS data between objects,
    """
    
    def get_sds_with_eager_loading(self, db: Session, sds_id: str) -> Optional[Sds]:
        """
        Get an SDS with all relationships loaded.
        This function loads each relationship individually to avoid issues with lazy="noload".
        
        Args:
            db: Database session
            sds_id: UUID of the SDS to retrieve
            
        Returns:
            Optional[Sds]: The SDS object with all relationships loaded or None if not found
        """
        # First load the basic SDS object
        sds = db.query(Sds).filter(
            Sds.uuid == sds_id,
            Sds.deleted_at.is_(None)
        ).first()
        
        if not sds:
            return None
            
        # Load SDS Type
        sds_type = db.query(SdsType).filter(
            SdsType.sds_id == sds_id
        ).first()
        sds.sds_type = sds_type
        
        # Load Section 8 base
        sds_section8_list = db.query(SdsSection8).filter(
            SdsSection8.sds_id == sds_id,
            SdsSection8.deleted_at.is_(None)
        ).all()
        sds.sds_section8_list = sds_section8_list
        
        # Load Section 14
        sds_section14 = db.query(SdsSection14).filter(
            SdsSection14.sds_id == sds_id,
            SdsSection14.deleted_at.is_(None)
        ).first()
        sds.sds_section14 = sds_section14
               
        # Load SDS products
        sds_products = db.query(SdsProduct).filter(
            SdsProduct.sds_id == sds_id,
            SdsProduct.deleted_at.is_(None)
        ).all()
        
        # Manually attach products to SDS
        sds.sds_products = sds_products
        
        # For each product, load all its relationships
        for product in sds_products:
            # Section 1 relationships
            product.sds_section1_manufacturers = db.query(SdsSection1Manufacturer).filter(
                SdsSection1Manufacturer.sds_id == sds_id,
                SdsSection1Manufacturer.sds_product_id == product.id,
                SdsSection1Manufacturer.deleted_at.is_(None)
            ).all()
            
            product.sds_section1_importers = db.query(SdsSection1Importer).filter(
                SdsSection1Importer.sds_id == sds_id,
                SdsSection1Importer.sds_product_id == product.id,
                SdsSection1Importer.deleted_at.is_(None)
            ).all()
            
            # Section 2 relationships
            product.sds_section2_list = db.query(SdsSection2).filter(
                SdsSection2.sds_id == sds_id,
                SdsSection2.sds_product_id == product.id,
                SdsSection2.deleted_at.is_(None)
            ).all()
            
            # For each Section2, load its hazards
            for section2 in product.sds_section2_list:
                section2.sds_section2_hazard_list = db.query(SdsSection2Hazard).filter(
                    SdsSection2Hazard.sds_id == sds_id,
                    SdsSection2Hazard.sds_section2_id == section2.id,
                    SdsSection2Hazard.deleted_at.is_(None)
                ).all()
            
            product.sds_section2_label = db.query(SdsSection2Label).filter(
                SdsSection2Label.sds_id == sds_id,
                SdsSection2Label.sds_product_id == product.id,
                SdsSection2Label.deleted_at.is_(None)
            ).first()
            
            # Section 3 relationships
            product.sds_section3 = db.query(SdsSection3).filter(
                SdsSection3.sds_id == sds_id,
                SdsSection3.sds_product_id == product.id,
                SdsSection3.deleted_at.is_(None)
            ).first()
            
            # Load Section 3 materials and CAS numbers
            if product.sds_section3:
                product.sds_section3.material_list = db.query(SdsSection3Material).filter(
                    SdsSection3Material.is_stated.is_(True),
                    SdsSection3Material.sds_id == sds_id,
                    SdsSection3Material.sds_section3_id == product.sds_section3.id,
                    SdsSection3Material.deleted_at.is_(None)
                ).all()
                
                # For each material, load its CAS numbers
                for material in product.sds_section3.material_list:
                    material.cas_list = db.query(SdsSection3Cas).filter(
                        SdsSection3Cas.sds_id == sds_id,
                        SdsSection3Cas.sds_section3_material_id == material.id,
                        SdsSection3Cas.deleted_at.is_(None)
                    ).all()

                # Load impurity_list for Section 3
                product.sds_section3.impurity_list = db.query(SdsSection3ImpurityMaterial).filter(
                    SdsSection3ImpurityMaterial.is_stated.is_(True),
                    SdsSection3ImpurityMaterial.sds_id == sds_id,
                    SdsSection3ImpurityMaterial.sds_section3_id == product.sds_section3.id,
                    SdsSection3ImpurityMaterial.deleted_at.is_(None)
                ).all()

                # For each impurity, load its CAS numbers
                for impurity in product.sds_section3.impurity_list:
                    impurity.cas_list = db.query(SdsSection3ImpurityCas).filter(
                        SdsSection3ImpurityCas.sds_id == sds_id,
                        SdsSection3ImpurityCas.sds_section3_impurity_material_id == impurity.id,
                        SdsSection3ImpurityCas.deleted_at.is_(None)
                    ).all()
            
            # Section 8 ACGIH relationships
            product.sds_section8_acgih_list = db.query(SdsSection8ACGIH).filter(
                SdsSection8ACGIH.sds_id == sds_id,
                SdsSection8ACGIH.sds_product_id == product.id,
                SdsSection8ACGIH.deleted_at.is_(None)
            ).all()
            
            # For each ACGIH, load its materials and CAS numbers
            for acgih in product.sds_section8_acgih_list:
                acgih.material_list = db.query(SdsSection8ACGIHMaterial).filter(
                    SdsSection8ACGIHMaterial.sds_id == sds_id,
                    SdsSection8ACGIHMaterial.sds_section8_acgih_id == acgih.id,
                    SdsSection8ACGIHMaterial.deleted_at.is_(None)
                ).all()
                
                # For each material, load its CAS numbers
                for material in acgih.material_list:
                    material.cas_list = db.query(SdsSection8ACGIHCas).filter(
                        SdsSection8ACGIHCas.sds_id == sds_id,
                        SdsSection8ACGIHCas.sds_section8_acgih_material_id == material.id,
                        SdsSection8ACGIHCas.deleted_at.is_(None)
                    ).all()
            
            # Section 8 JSOH relationships
            product.sds_section8_jsoh_list = db.query(SdsSection8JSOH).filter(
                SdsSection8JSOH.sds_id == sds_id,
                SdsSection8JSOH.sds_product_id == product.id,
                SdsSection8JSOH.deleted_at.is_(None)
            ).all()
            
            # For each JSOH, load its materials and CAS numbers
            for jsoh in product.sds_section8_jsoh_list:
                jsoh.material_list = db.query(SdsSection8JSOHMaterial).filter(
                    SdsSection8JSOHMaterial.sds_id == sds_id,
                    SdsSection8JSOHMaterial.sds_section8_jsoh_id == jsoh.id,
                    SdsSection8JSOHMaterial.deleted_at.is_(None)
                ).all()
                
                # For each material, load its CAS numbers
                for material in jsoh.material_list:
                    material.cas_list = db.query(SdsSection8JSOHCas).filter(
                        SdsSection8JSOHCas.sds_id == sds_id,
                        SdsSection8JSOHCas.sds_section8_jsoh_material_id == material.id,
                        SdsSection8JSOHCas.deleted_at.is_(None)
                    ).all()
            
            # Section 8 DNEL/DMEL relationships
            product.sds_section8_dnel_dmel_list = db.query(SdsSection8DNELDMEL).filter(
                SdsSection8DNELDMEL.sds_id == sds_id,
                SdsSection8DNELDMEL.sds_product_id == product.id,
                SdsSection8DNELDMEL.deleted_at.is_(None)
            ).all()
            
            # For each DNEL/DMEL, load its materials and CAS numbers
            for dnel_dmel in product.sds_section8_dnel_dmel_list:
                dnel_dmel.material_list = db.query(SdsSection8DNELDMELMaterial).filter(
                    SdsSection8DNELDMELMaterial.sds_id == sds_id,
                    SdsSection8DNELDMELMaterial.sds_section8_dnel_dmel_id == dnel_dmel.id,
                    SdsSection8DNELDMELMaterial.deleted_at.is_(None)
                ).all()
                
                # For each material, load its CAS numbers
                for material in dnel_dmel.material_list:
                    material.cas_list = db.query(SdsSection8DNELDMELCas).filter(
                        SdsSection8DNELDMELCas.sds_id == sds_id,
                        SdsSection8DNELDMELCas.sds_section8_dnel_dmel_material_id == material.id,
                        SdsSection8DNELDMELCas.deleted_at.is_(None)
                    ).all()
            
            # Section 9 relationships
            product.sds_section9_list = db.query(SdsSection9).filter(
                SdsSection9.sds_id == sds_id,
                SdsSection9.sds_product_id == product.id,
                SdsSection9.deleted_at.is_(None)
            ).all()
            
            product.sds_section9_boiling_point_list = db.query(SdsSection9BoilingPoint).filter(
                SdsSection9BoilingPoint.sds_id == sds_id,
                SdsSection9BoilingPoint.sds_product_id == product.id,
                SdsSection9BoilingPoint.deleted_at.is_(None)
            ).all()
            
            product.sds_section9_flash_point_list = db.query(SdsSection9FlashPoint).filter(
                SdsSection9FlashPoint.sds_id == sds_id,
                SdsSection9FlashPoint.sds_product_id == product.id,
                SdsSection9FlashPoint.deleted_at.is_(None)
            ).all()
            
            # Section 15 relationships
            product.sds_section15_list = db.query(SdsSection15).filter(
                SdsSection15.sds_id == sds_id,
                SdsSection15.sds_product_id == product.id,
                SdsSection15.deleted_at.is_(None)
            ).all()
            
            # For each Section15, load its materials and CAS numbers
            for section15 in product.sds_section15_list:
                section15.material_list = db.query(SdsSection15Material).filter(
                    SdsSection15Material.sds_id == sds_id,
                    SdsSection15Material.sds_section15_id == section15.id,
                    SdsSection15Material.deleted_at.is_(None)
                ).all()
                
                # For each material, load its CAS numbers
                for material in section15.material_list:
                    material.cas_list = db.query(SdsSection15Cas).filter(
                        SdsSection15Cas.sds_id == sds_id,
                        SdsSection15Cas.sds_section15_material_id == material.id,
                        SdsSection15Cas.deleted_at.is_(None)
                    ).all()    
        return sds
            
    def copy_products(self, db: Session, target_sds: Sds, source_products: List[SdsProduct]) -> List[SdsProduct]:
        """
        Copy all products from source SDS to target SDS.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            
        Returns:
            List[SdsProduct]: List of newly created product objects
        """
            
        new_products = []
        for product in source_products:
            if product.deleted_at is not None:
                continue
                
            new_product = SdsProduct(
                sds_id=target_sds.uuid,
                name=getattr(product, "name", "")
            )
            db.add(new_product)
            new_products.append(new_product)
            
        if new_products:
            db.flush()
            
        return new_products
        
    def copy_section1_manufacturers(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 1 manufacturers data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        manufacturers_to_add = []
        
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section1_manufacturers'):
                continue
                
            manufacturers_to_add.extend([
                SdsSection1Manufacturer(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    name=getattr(manufacturer, "name", ""),
                    address=getattr(manufacturer, "address", ""),
                    department=getattr(manufacturer, "department", ""),
                    phone=getattr(manufacturer, "phone", ""),
                    email=getattr(manufacturer, "email", "")
                )
                for manufacturer in source_product.sds_section1_manufacturers
                if getattr(manufacturer, "deleted_at", None) is None
            ])
        
        if manufacturers_to_add:
            db.add_all(manufacturers_to_add)
            db.flush()
            
    def copy_section1_importers(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 1 importers data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        importers_to_add = []
        
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section1_importers'):
                continue
                
            importers_to_add.extend([
                SdsSection1Importer(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    name=getattr(importer, "name", ""),
                    address=getattr(importer, "address", ""),
                    department=getattr(importer, "department", ""),
                    phone=getattr(importer, "phone", ""),
                    email=getattr(importer, "email", "")
                )
                for importer in source_product.sds_section1_importers
                if getattr(importer, "deleted_at", None) is None
            ])
        
        if importers_to_add:
            db.add_all(importers_to_add)
            db.flush()
            
    def copy_section2_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 2 data (hazards and classifications) from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        section2_mapping = {}
        
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section2_list'):
                continue
                
            new_section2_objects = [
                SdsSection2(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    item_id=getattr(section2, "item_id", None),
                    category_id=getattr(section2, "category_id", None)
                )
                for section2 in source_product.sds_section2_list
                if getattr(section2, "deleted_at", None) is None
            ]
            
            if new_section2_objects:
                db.add_all(new_section2_objects)
                db.flush()
                
                for idx, section2 in enumerate([s for s in source_product.sds_section2_list 
                                              if getattr(s, "deleted_at", None) is None]):
                    section2_mapping[section2.id] = new_section2_objects[idx]
        
        hazards_to_add = []
        
        for source_product in source_products:
            if not hasattr(source_product, 'sds_section2_list'):
                continue
                
            for section2 in source_product.sds_section2_list:
                if (getattr(section2, "deleted_at", None) is not None or 
                    section2.id not in section2_mapping or 
                    not hasattr(section2, 'sds_section2_hazard_list')):
                    continue
                
                hazards_to_add.extend([
                    SdsSection2Hazard(
                        sds_id=target_sds.uuid,
                        sds_section2_id=section2_mapping[section2.id].id,
                        hazard_id=getattr(hazard, "hazard_id", 0)
                    )
                    for hazard in section2.sds_section2_hazard_list
                    if getattr(hazard, "deleted_at", None) is None
                ])
        
        if hazards_to_add:
            db.add_all(hazards_to_add)
            db.flush()
    
    def copy_section2_labels(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 2 label data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        labels_to_add = []
        
        for i, source_product in enumerate(source_products):
            if i >= len(target_products):
                continue
                
            if not hasattr(source_product, 'sds_section2_label') or source_product.sds_section2_label is None:
                continue
                
            label = source_product.sds_section2_label
            if getattr(label, "deleted_at", None) is not None:
                continue
                
            new_label = SdsSection2Label(
                sds_id=target_sds.uuid,
                sds_product_id=target_products[i].id,
                signal_words=getattr(label, "signal_words", ""),
                bomb=getattr(label, "bomb", False),
                fire=getattr(label, "fire", False),
                fire_circle=getattr(label, "fire_circle", False),
                gas=getattr(label, "gas", False),
                toxic=getattr(label, "toxic", False),
                corrosion=getattr(label, "corrosion", False),
                exclamation=getattr(label, "exclamation", False),
                health=getattr(label, "health", False),
                environment=getattr(label, "environment", False)
            )
            labels_to_add.append(new_label)
        
        if labels_to_add:
            db.add_all(labels_to_add)
            db.flush()
            
    def copy_section3_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 3 data (materials and CAS numbers) from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
        
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section3') or not source_product.sds_section3:
                continue
            
            section3 = source_product.sds_section3
            if getattr(section3, "deleted_at", None) is not None:
                continue
            
            new_section3 = SdsSection3(
                sds_id=target_sds.uuid,
                sds_product_id=target_products[i].id,
                composition_id=getattr(section3, "composition_id", 0),
                synonyms=getattr(section3, "synonyms", []),
                aliases=getattr(section3, "aliases", []),
                chemical_properties=getattr(section3, "chemical_properties", []),
            )
            db.add(new_section3)
            db.flush()
            
            if not hasattr(section3, 'material_list') or not section3.material_list:
                continue
            
            materials = [
                material for material in section3.material_list 
                if getattr(material, "deleted_at", None) is None
            ]
            
            material_mapping = {}
            
            materials_to_add = []
            for material in materials:
                new_material = SdsSection3Material(
                    sds_id=target_sds.uuid,
                    sds_section3_id=new_section3.id,
                    material_name=getattr(material, "material_name", ""),
                    concentration=getattr(material, "concentration", ""),
                    encs_number=getattr(material, "encs_number", ""),
                    ishl_number=getattr(material, "ishl_number", ""),
                    is_stated=getattr(material, "is_stated", False),
                    concentration_inequality_sign=getattr(material, "concentration_inequality_sign", 0),
                    concentration_unit=getattr(material, "concentration_unit", ""),
                    concentration_min=getattr(material, "concentration_min", None),
                    concentration_max=getattr(material, "concentration_max", None)
                )
                materials_to_add.append(new_material)
                material_mapping[material.id] = new_material
            
            if materials_to_add:
                db.add_all(materials_to_add)
                db.flush()
            
            cas_numbers_to_add = []
            
            for material in materials:
                if material.id not in material_mapping:
                    continue
                    
                if not hasattr(material, 'cas_list') or not material.cas_list:
                    continue
                    
                cas_numbers_to_add.extend([
                    SdsSection3Cas(
                        sds_id=target_sds.uuid,
                        sds_section3_material_id=material_mapping[material.id].id,
                        cas_number=getattr(cas, "cas_number", "")
                    )
                    for cas in material.cas_list
                    if getattr(cas, "deleted_at", None) is None
                ])
            
            if cas_numbers_to_add:
                db.add_all(cas_numbers_to_add)
                db.flush()

            if hasattr(section3, 'impurity_list') and section3.impurity_list:
                impurities = [
                    impurity for impurity in section3.impurity_list
                    if getattr(impurity, "deleted_at", None) is None
                ]
                impurity_mapping = {}
                impurities_to_add = []
                for impurity in impurities:
                    new_impurity = SdsSection3ImpurityMaterial(
                        sds_id=target_sds.uuid,
                        sds_section3_id=new_section3.id,
                        material_name=getattr(impurity, "material_name", ""),
                        concentration=getattr(impurity, "concentration", ""),
                        encs_number=getattr(impurity, "encs_number", ""),
                        ishl_number=getattr(impurity, "ishl_number", ""),
                        is_stated=getattr(impurity, "is_stated", False),
                        concentration_inequality_sign=getattr(impurity, "concentration_inequality_sign", 0),
                        concentration_unit=getattr(impurity, "concentration_unit", ""),
                        concentration_min=getattr(impurity, "concentration_min", None),
                        concentration_max=getattr(impurity, "concentration_max", None)
                    )
                    impurities_to_add.append(new_impurity)
                    impurity_mapping[impurity.id] = new_impurity
                if impurities_to_add:
                    db.add_all(impurities_to_add)
                    db.flush()
                impurity_cas_numbers_to_add = []
                for impurity in impurities:
                    if impurity.id not in impurity_mapping:
                        continue
                    if not hasattr(impurity, 'cas_list') or not impurity.cas_list:
                        continue
                    impurity_cas_numbers_to_add.extend([
                        SdsSection3ImpurityCas(
                            sds_id=target_sds.uuid,
                            sds_section3_impurity_material_id=impurity_mapping[impurity.id].id,
                            cas_number=getattr(cas, "cas_number", "")
                        )
                        for cas in impurity.cas_list
                        if getattr(cas, "deleted_at", None) is None
                    ])
                if impurity_cas_numbers_to_add:
                    db.add_all(impurity_cas_numbers_to_add)
                    db.flush()
    
    def copy_section8_base(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_sds: Sds
    ) -> None:
        """
        Copy base Section 8 data from source SDS to target SDS.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_sds: Source SDS object with loaded relationships
        """
        if not hasattr(source_sds, 'sds_section8_list') or not source_sds.sds_section8_list:
            return
            
        section8_records = [
            section8 for section8 in source_sds.sds_section8_list
            if getattr(section8, "deleted_at", None) is None
        ]
        
        if not section8_records:
            return
            
        section8_to_add = [
            SdsSection8(
                sds_id=target_sds.uuid,
                skin_protection=getattr(section8, "skin_protection", "")
            )
            for section8 in section8_records
        ]
        
        if section8_to_add:
            db.add_all(section8_to_add)
            db.flush()
        
    def copy_section8_acgih(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 8 ACGIH data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section8_acgih_list') or not source_product.sds_section8_acgih_list:
                continue
                
            acgih_mapping = {}
            
            acgih_records = [
                acgih for acgih in source_product.sds_section8_acgih_list
                if getattr(acgih, "deleted_at", None) is None
            ]
            
            for acgih in acgih_records:
                new_acgih = SdsSection8ACGIH(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    category_id=getattr(acgih, "category_id", 0),
                    concentration=getattr(acgih, "concentration", None),
                    concentration_note=getattr(acgih, "concentration_note", ""),
                    concentration_unit=getattr(acgih, "concentration_unit", ""),
                    amount=getattr(acgih, "amount", None),
                    amount_note=getattr(acgih, "amount_note", ""),
                    amount_unit=getattr(acgih, "amount_unit", ""),
                    other=getattr(acgih, "other", "")
                )
                db.add(new_acgih)
                db.flush()
                
                acgih_mapping[acgih.id] = new_acgih
                
                if not hasattr(acgih, 'material_list') or not acgih.material_list:
                    continue
                    
                materials = [
                    material for material in acgih.material_list
                    if getattr(material, "deleted_at", None) is None
                ]
                
                if not materials:
                    continue
                    
                material_mapping = {}
                
                materials_to_add = []
                for material in materials:
                    new_material = SdsSection8ACGIHMaterial(
                        sds_id=target_sds.uuid,
                        sds_section8_acgih_id=new_acgih.id,
                        material_name=getattr(material, "material_name", "")
                    )
                    materials_to_add.append(new_material)
                    material_mapping[material.id] = new_material
                
                if materials_to_add:
                    db.add_all(materials_to_add)
                    db.flush()
                
                cas_numbers_to_add = []
                
                for material in materials:
                    if material.id not in material_mapping:
                        continue
                        
                    if not hasattr(material, 'cas_list') or not material.cas_list:
                        continue
                        
                    cas_numbers_to_add.extend([
                        SdsSection8ACGIHCas(
                            sds_id=target_sds.uuid,
                            sds_section8_acgih_material_id=material_mapping[material.id].id,
                            cas_number=getattr(cas, "cas_number", "")
                        )
                        for cas in material.cas_list
                        if getattr(cas, "deleted_at", None) is None
                    ])
                
                if cas_numbers_to_add:
                    db.add_all(cas_numbers_to_add)
                    db.flush()
                    
    def copy_section8_jsoh(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 8 JSOH data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section8_jsoh_list') or not source_product.sds_section8_jsoh_list:
                continue
            
            jsoh_records = [
                jsoh for jsoh in source_product.sds_section8_jsoh_list
                if getattr(jsoh, "deleted_at", None) is None
            ]
            
            if not jsoh_records:
                continue
                
            for jsoh in jsoh_records:
                new_jsoh = SdsSection8JSOH(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    category_concentration_id=getattr(jsoh, "category_concentration_id", 0),
                    category_dust_id=getattr(jsoh, "category_dust_id", 0),
                    category_dust_respirable_id=getattr(jsoh, "category_dust_respirable_id", 0),
                    concentration=getattr(jsoh, "concentration", None),
                    concentration_note=getattr(jsoh, "concentration_note", ""),
                    concentration_unit=getattr(jsoh, "concentration_unit", ""),
                    amount=getattr(jsoh, "amount", None),
                    amount_note=getattr(jsoh, "amount_note", ""),
                    amount_unit=getattr(jsoh, "amount_unit", ""),
                    other=getattr(jsoh, "other", "")
                )
                db.add(new_jsoh)
                db.flush()
                
                if not hasattr(jsoh, 'material_list') or not jsoh.material_list:
                    continue
                    
                materials = [
                    material for material in jsoh.material_list
                    if getattr(material, "deleted_at", None) is None
                ]
                
                if not materials:
                    continue
                    
                materials_to_add = []
                material_mapping = {}
                
                for material in materials:
                    new_material = SdsSection8JSOHMaterial(
                        sds_id=target_sds.uuid,
                        sds_section8_jsoh_id=new_jsoh.id,
                        material_name=getattr(material, "material_name", "")
                    )
                    materials_to_add.append(new_material)
                    material_mapping[material.id] = new_material
                
                if materials_to_add:
                    db.add_all(materials_to_add)
                    db.flush()
                
                cas_numbers_to_add = []
                
                for material in materials:
                    if material.id not in material_mapping:
                        continue
                        
                    if not hasattr(material, 'cas_list') or not material.cas_list:
                        continue
                        
                    cas_numbers_to_add.extend([
                        SdsSection8JSOHCas(
                            sds_id=target_sds.uuid,
                            sds_section8_jsoh_material_id=material_mapping[material.id].id,
                            cas_number=getattr(cas, "cas_number", "")
                        )
                        for cas in material.cas_list
                        if getattr(cas, "deleted_at", None) is None
                    ])
                
                if cas_numbers_to_add:
                    db.add_all(cas_numbers_to_add)
                    db.flush()
                    
    def copy_section8_dnel_dmel(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 8 DNEL/DMEL data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        for i, source_product in enumerate(source_products):
            if i >= len(target_products) or not hasattr(source_product, 'sds_section8_dnel_dmel_list') or not source_product.sds_section8_dnel_dmel_list:
                continue
            
            dnel_dmel_records = [
                dnel_dmel for dnel_dmel in source_product.sds_section8_dnel_dmel_list
                if getattr(dnel_dmel, "deleted_at", None) is None
            ]
            
            if not dnel_dmel_records:
                continue
                
            for dnel_dmel in dnel_dmel_records:
                new_dnel_dmel = SdsSection8DNELDMEL(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    category_user_id=getattr(dnel_dmel, "category_user_id", 0),
                    category_term_id=getattr(dnel_dmel, "category_term_id", 0),
                    category_dust_route_id=getattr(dnel_dmel, "category_dust_route_id", 0),
                    category_measurement_id=getattr(dnel_dmel, "category_measurement_id", 0),
                    concentration=getattr(dnel_dmel, "concentration", None),
                    concentration_note=getattr(dnel_dmel, "concentration_note", ""),
                    concentration_unit=getattr(dnel_dmel, "concentration_unit", ""),
                    amount=getattr(dnel_dmel, "amount", None),
                    amount_note=getattr(dnel_dmel, "amount_note", ""),
                    amount_unit=getattr(dnel_dmel, "amount_unit", ""),
                    other=getattr(dnel_dmel, "other", "")
                )
                db.add(new_dnel_dmel)
                db.flush()
                
                if not hasattr(dnel_dmel, 'material_list') or not dnel_dmel.material_list:
                    continue
                    
                materials = [
                    material for material in dnel_dmel.material_list
                    if getattr(material, "deleted_at", None) is None
                ]
                
                if not materials:
                    continue
                    
                materials_to_add = []
                material_mapping = {}
                
                for material in materials:
                    new_material = SdsSection8DNELDMELMaterial(
                        sds_id=target_sds.uuid,
                        sds_section8_dnel_dmel_id=new_dnel_dmel.id,
                        material_name=getattr(material, "material_name", "")
                    )
                    materials_to_add.append(new_material)
                    material_mapping[material.id] = new_material
                
                if materials_to_add:
                    db.add_all(materials_to_add)
                    db.flush()
                
                cas_numbers_to_add = []
                
                for material in materials:
                    if material.id not in material_mapping:
                        continue
                        
                    if not hasattr(material, 'cas_list') or not material.cas_list:
                        continue
                        
                    cas_numbers_to_add.extend([
                        SdsSection8DNELDMELCas(
                            sds_id=target_sds.uuid,
                            sds_section8_dnel_dmel_material_id=material_mapping[material.id].id,
                            cas_number=getattr(cas, "cas_number", "")
                        )
                        for cas in material.cas_list
                        if getattr(cas, "deleted_at", None) is None
                    ])
                
                if cas_numbers_to_add:
                    db.add_all(cas_numbers_to_add)
                    db.flush()
                    
    def copy_section9_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 9 data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
        
        section9_records_to_add = []
        boiling_points_to_add = []
        flash_points_to_add = []
            
        for i, source_product in enumerate(source_products):
            if i >= len(target_products):
                continue
                
            if hasattr(source_product, 'sds_section9_list') and source_product.sds_section9_list:
                for section9 in source_product.sds_section9_list:
                    if getattr(section9, "deleted_at", None) is None:
                        section9_records_to_add.append(SdsSection9(
                            sds_id=target_sds.uuid,
                            sds_product_id=target_products[i].id,
                            condition=getattr(section9, "condition", ""),
                            physical_condition=getattr(section9, "physical_condition", ""),
                            form=getattr(section9, "form", "")
                        ))
            
            if hasattr(source_product, 'sds_section9_boiling_point_list') and source_product.sds_section9_boiling_point_list:
                for boiling_point in source_product.sds_section9_boiling_point_list:
                    if getattr(boiling_point, "deleted_at", None) is None:
                        boiling_points_to_add.append(SdsSection9BoilingPoint(
                            sds_id=target_sds.uuid,
                            sds_product_id=target_products[i].id,
                            boiling_point_min=getattr(boiling_point, "boiling_point_min", None),
                            boiling_point_max=getattr(boiling_point, "boiling_point_max", None),
                            unit_id=getattr(boiling_point, "unit_id", 100),
                            boiling_point_inequality_sign=getattr(boiling_point, "boiling_point_inequality_sign", 0),
                            measurement_method=getattr(boiling_point, "measurement_method", "")
                        ))
                
            if hasattr(source_product, 'sds_section9_flash_point_list') and source_product.sds_section9_flash_point_list:
                for flash_point in source_product.sds_section9_flash_point_list:
                    if getattr(flash_point, "deleted_at", None) is None:
                        flash_points_to_add.append(SdsSection9FlashPoint(
                            sds_id=target_sds.uuid,
                            sds_product_id=target_products[i].id,
                            flash_point_min=getattr(flash_point, "flash_point_min", None),
                            flash_point_max=getattr(flash_point, "flash_point_max", None),
                            unit_id=getattr(flash_point, "unit_id", 100),
                            flash_point_inequality_sign=getattr(flash_point, "flash_point_inequality_sign", 0),
                            measurement_method=getattr(flash_point, "measurement_method", "")
                        ))
        
        if section9_records_to_add:
            db.add_all(section9_records_to_add)
            
        if boiling_points_to_add:
            db.add_all(boiling_points_to_add)
            
        if flash_points_to_add:
            db.add_all(flash_points_to_add)
        
        db.flush()
        
    def copy_section14_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_sds: Sds
    ) -> None:
        """
        Copy Section 14 data from source SDS to target SDS.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_sds: Source SDS object with loaded relationships
        """
        if not source_sds:
            return
            
        if not hasattr(source_sds, 'sds_section14') or source_sds.sds_section14 is None:
            return
            
        section14 = source_sds.sds_section14
        if getattr(section14, "deleted_at", None) is not None:
            return
        
        new_section14 = SdsSection14(
            sds_id=target_sds.uuid,
            un_number=getattr(section14, "un_number", "")
        )
        db.add(new_section14)
        db.flush()
        
    def copy_section15_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_products: List[SdsProduct], 
        target_products: List[SdsProduct]
    ) -> None:
        """
        Copy Section 15 data from source products to target products.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_products: List of source products with loaded relationships
            target_products: List of target products
        """
        if not source_products or not target_products:
            return
            
        for i, source_product in enumerate(source_products):
            if i >= len(target_products):
                continue
                
            if not hasattr(source_product, 'sds_section15_list') or not source_product.sds_section15_list:
                continue
                
            section15_records = [
                section15 for section15 in source_product.sds_section15_list
                if getattr(section15, "deleted_at", None) is None
            ]
            
            if not section15_records:
                continue
                
            for section15 in section15_records:
                new_section15 = SdsSection15(
                    sds_id=target_sds.uuid,
                    sds_product_id=target_products[i].id,
                    applicable=getattr(section15, "applicable", False),
                    text=getattr(section15, "text", ""),
                    law_id=getattr(section15, "law_id", 0),
                    regulation1_id=getattr(section15, "regulation1_id", 0),
                    regulation2_id=getattr(section15, "regulation2_id", 0),
                    regulation3_id=getattr(section15, "regulation3_id", 0),
                    regulation4_id=getattr(section15, "regulation4_id", 0),
                    regulation5_id=getattr(section15, "regulation5_id", 0)
                )
                db.add(new_section15)
                db.flush()

                if not hasattr(section15, 'material_list') or not section15.material_list:
                    continue
                    
                materials = [
                    material for material in section15.material_list
                    if getattr(material, "deleted_at", None) is None
                ]
                
                if not materials:
                    continue
                    
                materials_to_add = []
                material_mapping = {}
                
                for material in materials:
                    new_material = SdsSection15Material(
                        sds_id=target_sds.uuid,
                        sds_section15_id=new_section15.id,
                        material_name=getattr(material, "material_name", "")
                    )
                    materials_to_add.append(new_material)
                    material_mapping[material.id] = new_material
                
                if materials_to_add:
                    db.add_all(materials_to_add)
                    db.flush()
                
                cas_numbers_to_add = []
                
                for material in materials:
                    if material.id not in material_mapping:
                        continue
                        
                    if not hasattr(material, 'cas_list') or not material.cas_list:
                        continue
                        
                    cas_numbers_to_add.extend([
                        SdsSection15Cas(
                            sds_id=target_sds.uuid,
                            sds_section15_material_id=material_mapping[material.id].id,
                            cas_number=getattr(cas, "cas_number", "")
                        )
                        for cas in material.cas_list
                        if getattr(cas, "deleted_at", None) is None
                    ])
                
                if cas_numbers_to_add:
                    db.add_all(cas_numbers_to_add)
                    db.flush()
            
    def copy_sds_type_data(
        self, 
        db: Session, 
        target_sds: Sds, 
        source_sds: Sds
    ) -> None:
        """
        Copy SDS Type data from source SDS to target SDS.
        
        Args:
            db: Database session
            target_sds: Destination SDS object
            source_sds: Source SDS object with loaded relationships
        """
        if not source_sds:
            return
            
        if not hasattr(source_sds, 'sds_type') or source_sds.sds_type is None:
            return
            
        sds_type = source_sds.sds_type
        if getattr(sds_type, "deleted_at", None) is not None:
            return
            
        new_type = SdsType(
            sds_id=target_sds.uuid,
            language_id=getattr(sds_type, "language_id", None),
            fee=getattr(sds_type, "fee", 0),
            is_embedded=getattr(sds_type, "is_embedded", False)
        )
        db.add(new_type)
        db.flush()
        
    def perform_deep_copy(
        self,
        db: Session,
        target_sds: Sds,
        source_sds: Sds,
        copy_products=True,
        copy_section1_manufacturers=True,
        copy_section1_importers=True,
        copy_section2_data=True,
        copy_section2_labels=True,
        copy_section3_data=True,
        copy_section8_base=True,
        copy_section8_acgih=True,
        copy_section8_jsoh=True,
        copy_section8_dnel_dmel=True,
        copy_section9_data=True,
        copy_section14_data=True,
        copy_section15_data=True,
        copy_sds_type_data=True,
        copy_sds_published_at = True,
        copy_sds_revised_at = True,
        set_sds_section_updated_by_ai=True,
    ):
        """
        Deep copy SDS data from source_sds to target_sds, with configurable section copying.

        Args:
            db: SQLAlchemy session
            target_sds: Target SDS object
            source_sds: Source SDS object
            copy_products (bool): Whether to copy products, if false, will not copy nested objects such as manufacturers, importers, section1 even if their copy flags are true
            copy_section1_manufacturers (bool): Whether to copy section 1 manufacturers
            copy_section1_importers (bool): Whether to copy section 1 importers
            copy_section2_data (bool): Whether to copy section 2 data
            copy_section2_labels (bool): Whether to copy section 2 labels
            copy_section3_data (bool): Whether to copy section 3 data
            copy_section8_base (bool): Whether to copy section 8 base data
            copy_section8_acgih (bool): Whether to copy section 8 ACGIH data
            copy_section8_jsoh (bool): Whether to copy section 8 JSOH data
            copy_section8_dnel_dmel (bool): Whether to copy section 8 DNEL/DMEL data
            copy_section9_data (bool): Whether to copy section 9 data
            copy_section14_data (bool): Whether to copy section 14 data
            copy_section15_data (bool): Whether to copy section 15 data
            copy_sds_type_data (bool): Whether to copy SDS type data
            set_sds_section_updated_by_ai (bool): Whether to set sds_section_updated_by_ai
        """
        if not source_sds:
            return
        if not target_sds:
            return
        
        source_sds = self.get_sds_with_eager_loading(db, source_sds.uuid)
        if not source_sds:
            return

        new_products = []
        if copy_products:
            # First remove any existing products from the target SDS
            db.query(SdsProduct).filter(SdsProduct.sds_id == target_sds.uuid).delete()
            db.flush()
            
            new_products = self.copy_products(db, target_sds, source_sds.sds_products)
            db.flush()
            db.refresh(target_sds)

        if copy_section1_manufacturers and new_products:
            self.copy_section1_manufacturers(db, target_sds, source_sds.sds_products, new_products)
        if copy_section1_importers and new_products:
            self.copy_section1_importers(db, target_sds, source_sds.sds_products, new_products)
        if copy_section2_data and new_products:
            self.copy_section2_data(db, target_sds, source_sds.sds_products, new_products)
        if copy_section2_labels and new_products:
            self.copy_section2_labels(db, target_sds, source_sds.sds_products, new_products)
        if copy_section3_data and new_products:
            self.copy_section3_data(db, target_sds, source_sds.sds_products, new_products)
        if copy_section8_acgih and new_products:
            self.copy_section8_acgih(db, target_sds, source_sds.sds_products, new_products)
        if copy_section8_jsoh and new_products:
            self.copy_section8_jsoh(db, target_sds, source_sds.sds_products, new_products)
        if copy_section8_dnel_dmel and new_products:
            self.copy_section8_dnel_dmel(db, target_sds, source_sds.sds_products, new_products)
        if copy_section9_data and new_products:
            self.copy_section9_data(db, target_sds, source_sds.sds_products, new_products)
        if copy_section15_data and new_products:
            self.copy_section15_data(db, target_sds, source_sds.sds_products, new_products)

        if copy_section8_base:
            # Remove existing section8 base data
            db.query(SdsSection8).filter(SdsSection8.sds_id == target_sds.uuid).delete()
            db.flush()
            self.copy_section8_base(db, target_sds, source_sds)

        if copy_section14_data:
            # Remove existing section14 data
            db.query(SdsSection14).filter(SdsSection14.sds_id == target_sds.uuid).delete()
            db.flush()
            self.copy_section14_data(db, target_sds, source_sds)
        
        if copy_sds_type_data:
            # Remove existing SDS type data
            db.query(SdsType).filter(SdsType.sds_id == target_sds.uuid).delete()
            db.flush()
            self.copy_sds_type_data(db, target_sds, source_sds)

        if copy_sds_published_at:
            target_sds.published_at = source_sds.published_at
            db.flush()

        if copy_sds_revised_at:
            target_sds.revised_at = source_sds.revised_at
            db.flush()

        
        if set_sds_section_updated_by_ai:
            # Get or create SdsSectionUpdatedByAi record for this SDS
            sds_updated = db.query(SdsSectionUpdatedByAi).filter(
                SdsSectionUpdatedByAi.sds_id == target_sds.uuid
            ).first()
            
            if not sds_updated:
                sds_updated = SdsSectionUpdatedByAi(
                    sds_id=target_sds.uuid,
                    is_updated_product=False,
                    is_updated_section0=False,
                    is_updated_section1=False,
                    is_updated_section2_ghs=False,
                    is_updated_section2_label=False,
                    is_updated_section3=False,
                    is_updated_section8=False,
                    is_updated_section8_acgih=False,
                    is_updated_section8_jsoh=False,
                    is_updated_section8_dnel_dmel=False,
                    is_updated_section9=False,
                    is_updated_section14=False,
                    is_updated_section15=False
                )
                db.add(sds_updated)
            sds_updated.is_data_copied_via_sds_hash = True            
        db.flush()
    
    def get_hash_matches(self, db: Session, sds_list: List[schemas.SdsFileWithTag]) -> Dict[str, Sds]:
        """
        Find existing SDS records that match the hash values of the provided SDS list.
        
        Args:
            db: Database session
            sds_list: List of SDS items to check for hash matches
            
        Returns:
            Dict[str, Sds]: A dictionary with sds_uuid as key and matching SDS object as value
        """
        hash_matches = {}
        
        for sdsItem in sds_list:
            if hasattr(sdsItem, 'hash_value') and sdsItem.hash_value:
                matching_sds = crud.sds.get_by_hash(db=db, hash_value=sdsItem.hash_value)
                if matching_sds:
                    hash_matches[sdsItem.sds_uuid] = matching_sds
                    
        return hash_matches


sds_copy_by_hash = CRUDSdsCopyByHash(Sds)
