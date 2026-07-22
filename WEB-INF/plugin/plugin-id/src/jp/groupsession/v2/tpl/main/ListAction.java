package jp.groupsession.v2.tpl.main;

import java.sql.Connection;
import java.util.ArrayList;
import java.util.List;

import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

import jp.groupsession.v2.struts.AbstractGsAction;

import org.apache.struts.action.ActionForm;
import org.apache.struts.action.ActionForward;
import org.apache.struts.action.ActionMapping;

/**
 * <br>[機 能] mypluginのアクションクラス
 * <br>[解 説] 初期表示時にダミーの一覧を表示し、キーワード検索時は名称の部分一致で絞り込みます。
 * <br>[備 考] DBを使う場合は引数の Connection con を利用してください。
 *
 * @author
 */
public class ListAction extends AbstractGsAction {

	/**
	 * <br>[機 能] アクションを実行する
	 * <br>[解 説]
	 * <br>[備 考]
	 * @param map ActionMapping
	 * @param form ActionForm
	 * @param req HttpServletRequest
	 * @param res HttpServletResponse
	 * @param con DB Connection
	 * @return ActionForward
	 * @throws Exception 実行時例外
	 */
	@Override
	public ActionForward executeAction(ActionMapping map,
			ActionForm form,
			HttpServletRequest req,
			HttpServletResponse res,
			Connection con)
			throws Exception {

		ListForm mypluginForm = (ListForm) form;

		// ---- ここではダミーデータを使用しています ----
		// 実際のプラグインでは、この部分を con を使ったDBからの検索処理に置き換えてください。
		List<ListForm.Row> allRows = new ArrayList<ListForm.Row>();
		allRows.add(new ListForm.Row("1", "サンプルA", "2026/07/01"));
		allRows.add(new ListForm.Row("2", "サンプルB", "2026/07/10"));
		allRows.add(new ListForm.Row("3", "サンプルC", "2026/07/15"));

		String keyword = mypluginForm.getKeyword();
		List<ListForm.Row> filtered = new ArrayList<ListForm.Row>();
		if (keyword != null && keyword.length() > 0) {
			for (ListForm.Row row : allRows) {
				if (row.getName().contains(keyword)) {
					filtered.add(row);
				}
			}
		} else {
			filtered.addAll(allRows);
		}

		mypluginForm.setResultList(filtered);

		return map.getInputForward();
	}
}
