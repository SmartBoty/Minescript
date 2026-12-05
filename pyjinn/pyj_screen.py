#!python
from pyjinn_plus import ClassBuilder, TYPE_CHECKING
from system.pyj.minescript import set_timeout

class Screen:
    """
    Class for creating custom, blank screens with pyjinn!

    Pass down a string when creating a screen to name it something
    """
    def __init__(self):
        self.clss = ClassBuilder.new_class("org.smartboty.PyjScreen",
r"""
package org.smartboty;

import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import java.util.function.Consumer;
import java.util.function.BiConsumer;
import java.nio.file.Path;
import java.util.List;
import net.minecraft.client.Minecraft;

public class PyjScreen extends Screen {
    private RenderConsumer renderCallback;
    private Consumer<PyjScreen> openCallback;
    private Consumer<PyjScreen> closeCallback;
    private BiConsumer<PyjScreen,List<Path>> fileCallback;

    @FunctionalInterface
    public static interface RenderConsumer {
        void accept(GuiGraphicsExtractor GuiGraphics, int mx, int my, float delta);
    }

    public PyjScreen() {
        this("PyjScreen");
    }

    public PyjScreen(String name) {
        super(Component.literal(name));
    }

    @Override
    protected void extractBlurredBackground(GuiGraphicsExtractor ignored) {
        // disable bg blur
    }

    @Override
    public void extractBackground(GuiGraphicsExtractor graphics, int mouseX, int mouseY, float partialTick) {
        // disable the darkened bg overlay thingy
    }

    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics, int mouseX, int mouseY, float partialTick) {
        super.extractRenderState(graphics, mouseX, mouseY, partialTick);
        if (this.renderCallback != null) {
            this.renderCallback.accept(graphics, mouseX, mouseY, partialTick);
        }
    }

    @Override
    public void added() {
        if (this.openCallback != null) this.openCallback.accept(this);
    }

    @Override
    public void removed() {
        if (this.closeCallback != null) this.closeCallback.accept(this);
    }

    @Override
    public void onFilesDrop(List<Path> paths) {
        if (this.fileCallback != null) this.fileCallback.accept(this, paths);
    }

    public void onRender(RenderConsumer func) {
        this.renderCallback = func;
    }

    public void onOpen(Consumer<PyjScreen> func) {
        this.openCallback = func;
    }

    public void onClose(Consumer<PyjScreen> func) {
        this.closeCallback = func;
    }

    public void onFilesDropped(BiConsumer<PyjScreen,List<Path>> func) {
        this.fileCallback = func;
    }

    public void show() {
        Minecraft.getInstance().gui.setScreen(this);
    }
}
""")

    def __call__(self, name="PyjScreen"):
        return self.clss(name)

    def show_screen(self, screen):
        screen.show()
        set_timeout(lambda: screen.show(),0)

    if TYPE_CHECKING:
        from typing import Callable, Any
        def onRender(self, func:Callable[[Any,int,int,float],None]):
            """
            The passed down function will be called when the screen is rendered

            The args are (in this order):
            - GuiGraphicsExtractor
            - MouseX
            - MouseY
            - DeltaTime (in ticks)

            Implemented in Java
            """
        #def onOpen(self, func:Callable[[Screen],None]):
        #    """
        #    The passed down function will be called when the screen is shown
#
        #    Implemented in Java
        #    """
        #def onClose(self, func:Callable[[Screen],None]):
        #    """
        #    The passed down function will be called when the screen is hidden in any way
#
        #    Implemented in Java
        #    """
        def onFilesDropped(self, func:Callable[[Any],None]):
            """
            The passed down function will be called when the user drops file onto the screen

            Implemented in Java
            """
        @staticmethod
        def show_screen(screen:Screen):
            """
            Shows a screen
            """
        def __init__(self, name:str): pass
Screen = Screen()