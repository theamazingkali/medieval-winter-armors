package com.noir.medievalwinter.client;

import com.noir.medievalwinter.WinterArmorItem;
import software.bernie.geckolib.renderer.GeoArmorRenderer;

/**
 * Client-side GeckoLib armor renderer for Medieval Winter armor sets.
 */
public class WinterArmorRenderer extends GeoArmorRenderer<WinterArmorItem> {
    public WinterArmorRenderer(String armorSetId) {
        super(new WinterArmorModel(armorSetId));
    }
}
