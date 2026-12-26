# -*- coding: utf-8 -*-
#
import mod.server.extraServerApi as serverApi


class BlankServer(serverApi.GetServerSystemCls()):
    def __init__(self, namespace, name):
        super(BlankServer, self).__init__(namespace, name)
        self.ListenEvent()

    # 在类初始化的时候开始监听
    def ListenEvent(self):
        self.ListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(),
                            'LoadServerAddonScriptsAfter',
                            self, self.OnLoadServerAddon)

    # 取消监听
    def UnListenEvent(self):
        self.UnListenForEvent(serverApi.GetEngineNamespace(), serverApi.GetEngineSystemName(),
                              "LoadServerAddonScriptsAfter",
                              self, self.OnLoadServerAddon)

    # 在Destroy中调用反注册取消监听
    def Destroy(self):
        self.UnListenEvent()
        print('====服务端完成反注册====')

    def OnLoadServerAddon(self, data):
        print('=====服务器加载完mod时触发=====')
