package jp.groupsession.v2.tpl.admn;

import jp.groupsession.v2.struts.AbstractGsForm;
import jp.groupsession.v2.cmn.GSConst;
import jp.groupsession.v2.man.GSConstMain;

/**
 * <br>[機  能] 管理者設定メニュー画面のフォーム
 * <br>[解  説]
 * <br>[備  考]
 *
 * @author JTS
 */
public class MenuForm extends AbstractGsForm {

    /** 遷移元 メイン個人メニュー:2 メイン管理者メニュー:1 その他:0*/
    private int backScreen__ = GSConstMain.BACK_PLUGIN;
    /** メイン管理者権限フラグ*/
    private boolean gsAdminFlg__ = false;
    /** ショートメール使用可否*/
    private int canSmlUse__ = GSConst.PLUGIN_NOT_USE;

    /**
     * <p>backScreen を取得します。
     * @return backScreen
     */
    public int getBackScreen() {
        return backScreen__;
    }

    /**
     * <p>backScreen をセットします。
     * @param backScreen backScreen
     */
    public void setBackScreen(int backScreen) {
        backScreen__ = backScreen;
    }

    /**
     * <p>gsAdminFlg を取得します。
     * @return gsAdminFlg
     */
    public boolean isGsAdminFlg() {
        return gsAdminFlg__;
    }

    /**
     * <p>gsAdminFlg をセットします。
     * @param setGsAdminFlg gsAdminFlg
     */
    public void setGsAdminFlg(boolean gsAdminFlg) {
        gsAdminFlg__ = gsAdminFlg;
    }

    /**
     * <p>canSmlUse を取得します。
     * @return canSmlUse
     */
    public int getCanSmlUse() {
        return canSmlUse__;
    }

    /**
     * <p>canSmlUse をセットします。
     * @param canSmlUse canSmlUse
     */
    public void setCanSmlUse(int canSmlUse) {
        canSmlUse__ = canSmlUse;
    }
}
