package com.noir.medievalwinter;

import net.minecraftforge.common.ForgeConfigSpec;

public final class WinterConfig {
    public static final ForgeConfigSpec COMMON_SPEC;
    public static final Common COMMON;

    static {
        ForgeConfigSpec.Builder builder = new ForgeConfigSpec.Builder();
        COMMON = new Common(builder);
        COMMON_SPEC = builder.build();
    }

    public static final class Common {
        public final ForgeConfigSpec.IntValue hypothermiaIntervalTicks;
        public final ForgeConfigSpec.DoubleValue hypothermiaDamage;
        public final ForgeConfigSpec.DoubleValue furWarmthPerPiece;
        public final ForgeConfigSpec.DoubleValue furColdResPerPiece;
        public final ForgeConfigSpec.DoubleValue furWetColdPenaltyPerPiece;
        public final ForgeConfigSpec.DoubleValue linedIronWarmthPerPiece;
        public final ForgeConfigSpec.DoubleValue linedIronColdResPerPiece;
        public final ForgeConfigSpec.DoubleValue linedIronWetColdPenaltyPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticIronWarmthPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticIronColdResPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticIronWetColdPenaltyPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticParkaWarmthPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticParkaColdResPerPiece;
        public final ForgeConfigSpec.DoubleValue arcticParkaWetColdPenaltyPerPiece;

        public Common(ForgeConfigSpec.Builder b) {
            b.push("hypothermia");
            hypothermiaIntervalTicks = b.comment("Ticks between lethal hypothermia damage ticks (default 240 = 12s).")
                    .defineInRange("hypothermiaIntervalTicks", 240, 20, 1200);
            hypothermiaDamage = b.comment("Damage dealt per hypothermia tick (does not stop at 1 HP).")
                    .defineInRange("hypothermiaDamage", 0.5, 0.25, 10.0);
            b.pop();

            b.push("winter_armor");
            furWarmthPerPiece = b.defineInRange("furWarmthPerPiece", 1.2, 0.0, 10.0);
            furColdResPerPiece = b.defineInRange("furColdResPerPiece", 2.5, 0.0, 15.0);
            furWetColdPenaltyPerPiece = b.defineInRange("furWetColdPenaltyPerPiece", 1.8, 0.0, 10.0);

            linedIronWarmthPerPiece = b.defineInRange("linedIronWarmthPerPiece", 0.75, 0.0, 10.0);
            linedIronColdResPerPiece = b.defineInRange("linedIronColdResPerPiece", 1.75, 0.0, 15.0);
            linedIronWetColdPenaltyPerPiece = b.defineInRange("linedIronWetColdPenaltyPerPiece", 2.2, 0.0, 10.0);

            arcticIronWarmthPerPiece = b.defineInRange("arcticIronWarmthPerPiece", 1.0, 0.0, 10.0);
            arcticIronColdResPerPiece = b.defineInRange("arcticIronColdResPerPiece", 2.1, 0.0, 15.0);
            arcticIronWetColdPenaltyPerPiece = b.defineInRange("arcticIronWetColdPenaltyPerPiece", 1.95, 0.0, 10.0);

            arcticParkaWarmthPerPiece = b.defineInRange("arcticParkaWarmthPerPiece", 1.2, 0.0, 10.0);
            arcticParkaColdResPerPiece = b.defineInRange("arcticParkaColdResPerPiece", 2.5, 0.0, 15.0);
            arcticParkaWetColdPenaltyPerPiece = b.defineInRange("arcticParkaWetColdPenaltyPerPiece", 1.8, 0.0, 10.0);
            b.pop();
        }
    }
}
