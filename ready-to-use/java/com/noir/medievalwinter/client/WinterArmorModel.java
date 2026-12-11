package com.noir.medievalwinter.client;

import com.noir.medievalwinter.MedievalWinterMod;
import com.noir.medievalwinter.WinterArmorItem;
import net.minecraft.resources.ResourceLocation;
import software.bernie.geckolib.model.GeoModel;

/**
 * Resolves GeckoLib geometry, texture, and animation assets for winter armor sets.
 */
public class WinterArmorModel extends GeoModel<WinterArmorItem> {
    private final ResourceLocation modelResource;
    private final ResourceLocation textureResource;
    private final ResourceLocation animationResource;

    public WinterArmorModel(String armorSetId) {
        this.modelResource = new ResourceLocation(MedievalWinterMod.MOD_ID, "geo/armor/" + armorSetId + ".geo.json");
        this.textureResource = new ResourceLocation(MedievalWinterMod.MOD_ID, "textures/armor/" + armorSetId + ".png");
        this.animationResource = new ResourceLocation(MedievalWinterMod.MOD_ID, "animations/armor/" + armorSetId + ".animation.json");
    }

    @Override
    public ResourceLocation getModelResource(WinterArmorItem animatable) {
        return modelResource;
    }

    @Override
    public ResourceLocation getTextureResource(WinterArmorItem animatable) {
        return textureResource;
    }

    @Override
    public ResourceLocation getAnimationResource(WinterArmorItem animatable) {
        return animationResource;
    }
}
