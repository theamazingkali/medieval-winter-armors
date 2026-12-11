package com.noir.medievalwinter;

import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ArmorMaterial;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.crafting.Ingredient;
import net.minecraftforge.registries.DeferredRegister;
import net.minecraftforge.registries.ForgeRegistries;
import net.minecraftforge.registries.RegistryObject;

import java.util.EnumMap;
import java.util.function.Supplier;

public final class ModItems {
    public static final DeferredRegister<Item> ITEMS =
            DeferredRegister.create(ForgeRegistries.ITEMS, MedievalWinterMod.MOD_ID);

    public static final DeferredRegister<CreativeModeTab> CREATIVE_TABS =
            DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MedievalWinterMod.MOD_ID);

    public static final ArmorMaterial FUR_WINTER_MATERIAL = new SimpleArmorMaterial(
            MedievalWinterMod.MOD_ID + ":fur_winter",
            14,
            new int[]{2, 5, 4, 2},
            12,
            SoundEvents.ARMOR_EQUIP_LEATHER,
            0.0F,
            0.0F,
            () -> Ingredient.of(Items.LEATHER)
    );

    public static final ArmorMaterial LINED_IRON_MATERIAL = new SimpleArmorMaterial(
            MedievalWinterMod.MOD_ID + ":lined_iron",
            18,
            new int[]{2, 6, 5, 2},
            9,
            SoundEvents.ARMOR_EQUIP_IRON,
            0.5F,
            0.0F,
            () -> Ingredient.of(Items.IRON_INGOT)
    );

    public static final ArmorMaterial ARCTIC_IRON_MATERIAL = new SimpleArmorMaterial(
            MedievalWinterMod.MOD_ID + ":arctic_iron",
            16,
            new int[]{2, 6, 5, 2},
            11,
            SoundEvents.ARMOR_EQUIP_IRON,
            0.25F,
            0.0F,
            () -> Ingredient.of(Items.IRON_INGOT)
    );

    public static final ArmorMaterial ARCTIC_PARKA_MATERIAL = new SimpleArmorMaterial(
            MedievalWinterMod.MOD_ID + ":arctic_parka",
            14,
            new int[]{2, 5, 4, 2},
            12,
            SoundEvents.ARMOR_EQUIP_LEATHER,
            0.0F,
            0.0F,
            () -> Ingredient.of(Items.LEATHER)
    );

    // 1. Fully Padded Fur Winter Armor (high insulation, light protection, worse when wet)
    public static final RegistryObject<Item> FUR_WINTER_HELMET = ITEMS.register("fur_winter_helmet",
            () -> new WinterArmorItem("fur_winter", FUR_WINTER_MATERIAL, ArmorItem.Type.HELMET, new Item.Properties()));
    public static final RegistryObject<Item> FUR_WINTER_CHESTPLATE = ITEMS.register("fur_winter_chestplate",
            () -> new WinterArmorItem("fur_winter", FUR_WINTER_MATERIAL, ArmorItem.Type.CHESTPLATE, new Item.Properties()));
    public static final RegistryObject<Item> FUR_WINTER_LEGGINGS = ITEMS.register("fur_winter_leggings",
            () -> new WinterArmorItem("fur_winter", FUR_WINTER_MATERIAL, ArmorItem.Type.LEGGINGS, new Item.Properties()));
    public static final RegistryObject<Item> FUR_WINTER_BOOTS = ITEMS.register("fur_winter_boots",
            () -> new WinterArmorItem("fur_winter", FUR_WINTER_MATERIAL, ArmorItem.Type.BOOTS, new Item.Properties()));

    // 2. Fur-Lined Iron Armor (iron combat protection + insulation, worse when wet)
    public static final RegistryObject<Item> LINED_IRON_HELMET = ITEMS.register("lined_iron_helmet",
            () -> new WinterArmorItem("lined_iron", LINED_IRON_MATERIAL, ArmorItem.Type.HELMET, new Item.Properties()));
    public static final RegistryObject<Item> LINED_IRON_CHESTPLATE = ITEMS.register("lined_iron_chestplate",
            () -> new WinterArmorItem("lined_iron", LINED_IRON_MATERIAL, ArmorItem.Type.CHESTPLATE, new Item.Properties()));
    public static final RegistryObject<Item> LINED_IRON_LEGGINGS = ITEMS.register("lined_iron_leggings",
            () -> new WinterArmorItem("lined_iron", LINED_IRON_MATERIAL, ArmorItem.Type.LEGGINGS, new Item.Properties()));
    public static final RegistryObject<Item> LINED_IRON_BOOTS = ITEMS.register("lined_iron_boots",
            () -> new WinterArmorItem("lined_iron", LINED_IRON_MATERIAL, ArmorItem.Type.BOOTS, new Item.Properties()));

    // 3. Arctic Iron Armor (warm arctic poncho-coat + brushed cold-steel protection, worse when wet)
    public static final RegistryObject<Item> ARCTIC_IRON_HELMET = ITEMS.register("arctic_iron_helmet",
            () -> new WinterArmorItem("arctic_iron", ARCTIC_IRON_MATERIAL, ArmorItem.Type.HELMET, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_IRON_CHESTPLATE = ITEMS.register("arctic_iron_chestplate",
            () -> new WinterArmorItem("arctic_iron", ARCTIC_IRON_MATERIAL, ArmorItem.Type.CHESTPLATE, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_IRON_LEGGINGS = ITEMS.register("arctic_iron_leggings",
            () -> new WinterArmorItem("arctic_iron", ARCTIC_IRON_MATERIAL, ArmorItem.Type.LEGGINGS, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_IRON_BOOTS = ITEMS.register("arctic_iron_boots",
            () -> new WinterArmorItem("arctic_iron", ARCTIC_IRON_MATERIAL, ArmorItem.Type.BOOTS, new Item.Properties()));

    // 4. Arctic Parka Armor (traditional Arctic fur-ruffed anorak & mukluks, warm fur variant)
    public static final RegistryObject<Item> ARCTIC_PARKA_HELMET = ITEMS.register("arctic_parka_helmet",
            () -> new WinterArmorItem("arctic_parka", ARCTIC_PARKA_MATERIAL, ArmorItem.Type.HELMET, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_PARKA_CHESTPLATE = ITEMS.register("arctic_parka_chestplate",
            () -> new WinterArmorItem("arctic_parka", ARCTIC_PARKA_MATERIAL, ArmorItem.Type.CHESTPLATE, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_PARKA_LEGGINGS = ITEMS.register("arctic_parka_leggings",
            () -> new WinterArmorItem("arctic_parka", ARCTIC_PARKA_MATERIAL, ArmorItem.Type.LEGGINGS, new Item.Properties()));
    public static final RegistryObject<Item> ARCTIC_PARKA_BOOTS = ITEMS.register("arctic_parka_boots",
            () -> new WinterArmorItem("arctic_parka", ARCTIC_PARKA_MATERIAL, ArmorItem.Type.BOOTS, new Item.Properties()));

    public static final RegistryObject<CreativeModeTab> MAIN_TAB = CREATIVE_TABS.register("main",
            () -> CreativeModeTab.builder()
                    .title(Component.translatable("itemGroup.medieval_winter"))
                    .icon(() -> new ItemStack(FUR_WINTER_CHESTPLATE.get()))
                    .displayItems((params, output) -> {
                        output.accept(FUR_WINTER_HELMET.get());
                        output.accept(FUR_WINTER_CHESTPLATE.get());
                        output.accept(FUR_WINTER_LEGGINGS.get());
                        output.accept(FUR_WINTER_BOOTS.get());
                        output.accept(LINED_IRON_HELMET.get());
                        output.accept(LINED_IRON_CHESTPLATE.get());
                        output.accept(LINED_IRON_LEGGINGS.get());
                        output.accept(LINED_IRON_BOOTS.get());
                        output.accept(ARCTIC_IRON_HELMET.get());
                        output.accept(ARCTIC_IRON_CHESTPLATE.get());
                        output.accept(ARCTIC_IRON_LEGGINGS.get());
                        output.accept(ARCTIC_IRON_BOOTS.get());
                        output.accept(ARCTIC_PARKA_HELMET.get());
                        output.accept(ARCTIC_PARKA_CHESTPLATE.get());
                        output.accept(ARCTIC_PARKA_LEGGINGS.get());
                        output.accept(ARCTIC_PARKA_BOOTS.get());
                    })
                    .build());

    private static final class SimpleArmorMaterial implements ArmorMaterial {
        private static final EnumMap<ArmorItem.Type, Integer> HEALTH_PER_SLOT = new EnumMap<>(ArmorItem.Type.class);
        static {
            HEALTH_PER_SLOT.put(ArmorItem.Type.BOOTS, 13);
            HEALTH_PER_SLOT.put(ArmorItem.Type.LEGGINGS, 15);
            HEALTH_PER_SLOT.put(ArmorItem.Type.CHESTPLATE, 16);
            HEALTH_PER_SLOT.put(ArmorItem.Type.HELMET, 11);
        }

        private final String name;
        private final int durabilityMultiplier;
        private final int[] protection;
        private final int enchantability;
        private final SoundEvent equipSound;
        private final float toughness;
        private final float knockbackResistance;
        private final Supplier<Ingredient> repairIngredient;

        SimpleArmorMaterial(String name, int durabilityMultiplier, int[] protection, int enchantability,
                            SoundEvent equipSound, float toughness, float knockbackResistance,
                            Supplier<Ingredient> repairIngredient) {
            this.name = name;
            this.durabilityMultiplier = durabilityMultiplier;
            this.protection = protection;
            this.enchantability = enchantability;
            this.equipSound = equipSound;
            this.toughness = toughness;
            this.knockbackResistance = knockbackResistance;
            this.repairIngredient = repairIngredient;
        }

        @Override public int getDurabilityForType(ArmorItem.Type type) { return HEALTH_PER_SLOT.get(type) * durabilityMultiplier; }
        @Override public int getDefenseForType(ArmorItem.Type type) { return protection[type.ordinal()]; }
        @Override public int getEnchantmentValue() { return enchantability; }
        @Override public SoundEvent getEquipSound() { return equipSound; }
        @Override public Ingredient getRepairIngredient() { return repairIngredient.get(); }
        @Override public String getName() { return name; }
        @Override public float getToughness() { return toughness; }
        @Override public float getKnockbackResistance() { return knockbackResistance; }
    }
}
