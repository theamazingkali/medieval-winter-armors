package com.noir.medievalwinter;

import net.minecraft.ChatFormatting;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.registries.ForgeRegistries;
import sfiomn.legendarysurvivaloverhaul.api.temperature.TemperatureEnum;
import sfiomn.legendarysurvivaloverhaul.api.temperature.TemperatureUtil;
import sereneseasons.api.season.Season;
import sereneseasons.api.season.SeasonHelper;

import java.util.UUID;

public final class WinterTemperatureHandler {
    private static final UUID WARMTH_MOD_UUID = UUID.fromString("9c8b4e31-4f5a-4b11-9d2a-112233445566");
    private static final UUID COLD_RES_MOD_UUID = UUID.fromString("9c8b4e31-4f5a-4b11-9d2a-665544332211");
    private static final ResourceLocation LSO_FROSTBITE_ID = new ResourceLocation("legendarysurvivaloverhaul", "frostbite");
    private static final String TAG_WETNESS = "medieval_winter_wetness";
    private static final String TAG_HYPO_TICKS = "medieval_winter_hypo_ticks";

    private WinterTemperatureHandler() {}

    @SubscribeEvent
    public static void onPlayerTick(TickEvent.PlayerTickEvent event) {
        if (event.phase != TickEvent.Phase.END || !(event.player instanceof ServerPlayer player)) return;
        if (!player.isAlive() || player.isCreative() || player.isSpectator()) return;
        if (player.tickCount % 20 != 0) return;

        CompoundTag data = player.getPersistentData();
        int wetness = updateWetness(player, data);
        boolean isWet = wetness >= 40;
        boolean hypothermiaAllowed = canCauseHypothermia(player, isWet);

        applyArmorTemperatureModifiers(player, isWet && hypothermiaAllowed, wetness);
        applyLethalHypothermia(player, data, hypothermiaAllowed);
    }

    private static boolean canCauseHypothermia(ServerPlayer player, boolean isWet) {
        Season season = SeasonHelper.getSeasonState(player.level()).getSeason();
        if (season == Season.AUTUMN || season == Season.WINTER) return true;
        if (player.level().getBiome(player.blockPosition()).value().coldEnoughToSnow(player.blockPosition())) return true;
        return !player.level().isDay() && isWet;
    }

    private static int updateWetness(ServerPlayer player, CompoundTag data) {
        int wetness = data.getInt(TAG_WETNESS);
        if (player.isInWaterOrBubble()) {
            wetness = Math.min(100, wetness + 12);
        } else if (player.level().isRainingAt(player.blockPosition().above())) {
            // Rain only dampens outer layers slowly and caps at 50%
            if (wetness < 50) {
                wetness = Math.min(50, wetness + 2);
            }
        } else {
            int dryRate = player.isOnFire() ? 25 : 4;
            wetness = Math.max(0, wetness - dryRate);
        }
        data.putInt(TAG_WETNESS, wetness);
        return wetness;
    }

    private static void applyArmorTemperatureModifiers(ServerPlayer player, boolean isWet, int wetness) {
        int furCount = 0;
        int linedIronCount = 0;
        int arcticIronCount = 0;
        int arcticParkaCount = 0;

        for (EquipmentSlot slot : new EquipmentSlot[]{EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET}) {
            ItemStack stack = player.getItemBySlot(slot);
            if (stack.isEmpty() || !(stack.getItem() instanceof WinterArmorItem winterArmor)) continue;
            switch (winterArmor.getArmorSetId()) {
                case "fur_winter" -> furCount++;
                case "lined_iron" -> linedIronCount++;
                case "arctic_iron" -> arcticIronCount++;
                case "arctic_parka" -> arcticParkaCount++;
                default -> {}
            }
        }

        double[] totals = new double[]{0.0D, 0.0D};
        double wetFactor = wetness / 100.0D;

        applySetModifier(totals, furCount, isWet, wetFactor,
                WinterConfig.COMMON.furWarmthPerPiece.get(),
                WinterConfig.COMMON.furColdResPerPiece.get(),
                WinterConfig.COMMON.furWetColdPenaltyPerPiece.get(),
                0.2D);
        applySetModifier(totals, linedIronCount, isWet, wetFactor,
                WinterConfig.COMMON.linedIronWarmthPerPiece.get(),
                WinterConfig.COMMON.linedIronColdResPerPiece.get(),
                WinterConfig.COMMON.linedIronWetColdPenaltyPerPiece.get(),
                0.15D);
        applySetModifier(totals, arcticIronCount, isWet, wetFactor,
                WinterConfig.COMMON.arcticIronWarmthPerPiece.get(),
                WinterConfig.COMMON.arcticIronColdResPerPiece.get(),
                WinterConfig.COMMON.arcticIronWetColdPenaltyPerPiece.get(),
                0.18D);
        applySetModifier(totals, arcticParkaCount, isWet, wetFactor,
                WinterConfig.COMMON.arcticParkaWarmthPerPiece.get(),
                WinterConfig.COMMON.arcticParkaColdResPerPiece.get(),
                WinterConfig.COMMON.arcticParkaWetColdPenaltyPerPiece.get(),
                0.2D);

        TemperatureUtil.addTemperatureModifier(player, totals[0], WARMTH_MOD_UUID);
        TemperatureUtil.addColdResistanceModifier(player, totals[1], COLD_RES_MOD_UUID);

        if (isWet && (furCount + linedIronCount + arcticIronCount + arcticParkaCount) > 0 && player.tickCount % 100 == 0) {
            player.displayClientMessage(
                    Component.literal("Tu ropa de invierno está empapada (" + wetness + "%): pierdes calor rápidamente.")
                            .withStyle(ChatFormatting.AQUA),
                    true
            );
        }
    }

    private static void applySetModifier(
            double[] totals, int count, boolean isWet, double wetFactor,
            double warmthPerPiece, double coldResPerPiece, double wetPenaltyPerPiece, double wetColdResRetention) {
        if (count <= 0) return;
        if (isWet) {
            // Wet winter clothing loses insulation proportionally instead of turning into an ice-pack
            double retention = Math.max(0.25D, 1.0D - (0.65D * wetFactor));
            totals[0] += count * (warmthPerPiece * retention) - (count * 0.25D * wetFactor);
            totals[1] += count * (coldResPerPiece * Math.max(wetColdResRetention, retention));
        } else {
            totals[0] += count * warmthPerPiece;
            totals[1] += count * coldResPerPiece;
        }
    }

    private static void applyLethalHypothermia(ServerPlayer player, CompoundTag data, boolean hypothermiaAllowed) {
        MobEffect frostbite = ForgeRegistries.MOB_EFFECTS.getValue(LSO_FROSTBITE_ID);
        boolean hasFrostbite = frostbite != null && player.hasEffect(frostbite);

        // Only deal lethal hypothermia in autumn/winter, snowy biomes, or cold wet nights
        if (!hypothermiaAllowed || !hasFrostbite) {
            data.putInt(TAG_HYPO_TICKS, 0);
            return;
        }

        int hypoTicks = data.getInt(TAG_HYPO_TICKS) + 20;
        int interval = WinterConfig.COMMON.hypothermiaIntervalTicks.get();
        if (hypoTicks >= interval) {
            hypoTicks = 0;
            float dmg = WinterConfig.COMMON.hypothermiaDamage.get().floatValue();
            // Inflicts real lethal freeze damage (can kill the player instead of stopping at 1 HP)
            player.hurt(player.damageSources().freeze(), dmg);
            player.displayClientMessage(
                    Component.literal("Hipotermia severa: necesitas calor o refugio.")
                            .withStyle(ChatFormatting.BLUE, ChatFormatting.BOLD),
                    true
            );
        }
        data.putInt(TAG_HYPO_TICKS, hypoTicks);
    }
}
