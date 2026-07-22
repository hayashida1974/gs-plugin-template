package jp.groupsession.v2.tpl.main;

import java.io.Serializable;
import java.util.ArrayList;
import java.util.List;

import jp.groupsession.v2.struts.AbstractGsForm;

/**
 * <br>[機 能] mypluginのフォームクラス
 * <br>[解 説]
 * <br>[備 考]
 *
 * @author
 */
public class ListForm extends AbstractGsForm {

	private static final long serialVersionUID = 1L;

	/** 検索キーワード */
	private String keyword = "";

	/** 一覧表示用の結果リスト */
	private List<Row> resultList = new ArrayList<Row>();

	public String getKeyword() {
		return keyword;
	}

	public void setKeyword(String keyword) {
		this.keyword = keyword;
	}

	public List<Row> getResultList() {
		return resultList;
	}

	public void setResultList(List<Row> resultList) {
		this.resultList = resultList;
	}

	/**
	 * <br>[機 能] 一覧の1行分を表す簡易DTO（画面表示用）
	 * <br>[解 説] 実際のプラグインではDBのレコードに置き換えてください。
	 * <br>[備 考]
	 */
	public static class Row implements Serializable {

		private static final long serialVersionUID = 1L;

		private String id;
		private String name;
		private String regDate;

		public Row() {
		}

		public Row(String id, String name, String regDate) {
			this.id = id;
			this.name = name;
			this.regDate = regDate;
		}

		public String getId() {
			return id;
		}

		public void setId(String id) {
			this.id = id;
		}

		public String getName() {
			return name;
		}

		public void setName(String name) {
			this.name = name;
		}

		public String getRegDate() {
			return regDate;
		}

		public void setRegDate(String regDate) {
			this.regDate = regDate;
		}
	}
}
