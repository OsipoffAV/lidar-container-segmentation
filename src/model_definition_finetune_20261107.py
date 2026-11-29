class ContainerCenterModel(nn.Module):

    def __init__(self):
        super().__init__()
        self.backbone = PointTransformerV3(in_channels=4, order=('z', 'z-trans'), stride=(2, 2), enc_depths=(1, 1, 1), enc_channels=(16, 32, 64), enc_num_head=(2, 4, 8), enc_patch_size=(256, 256, 256), dec_depths=(1, 1), dec_channels=(32, 32), dec_num_head=(4, 4), dec_patch_size=(256, 256), enable_flash=False, upcast_attention=True, upcast_softmax=True, drop_path=0.0, shuffle_orders=False, cls_mode=False)
        self.semantic_head = nn.Linear(32, 2)
        self.offset_head = nn.Linear(32, 3)

    def forward(self, data):
        point = self.backbone(data)
        return (self.semantic_head(point.feat), self.offset_head(point.feat))