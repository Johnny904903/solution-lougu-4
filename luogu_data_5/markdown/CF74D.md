# CF74D Hanger

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF74D

## 题目描述

在一家非常大且知名的公司中，有一间衣帽间，里面有一个挂衣架。挂衣架上有 $ n $ 个钩子，排成一行，从左到右依次编号为 1 到 $ n $。

公司员工的工作时间安排十分复杂。当一天工作开始时，所有员工都不在公司，挂衣架是空的。在某些时刻，会有员工到来或离开。

当某位员工到来时，他会将外套挂在一个可用的钩子上。为了尽量减少对同事的打扰，选择挂外套的钩子是有原则的：首先，员工选择一段连续的可用钩子中最长的一段。如果有多个这样的段，则选最靠右的。然后将外套挂在这段的中间位置。如果段中有偶数个钩子，则选择两个中间钩子中较靠右的一个。

当一个员工离开时，他会取下自己的外套。由于公司员工互相尊重，没有人会拿错外套。

公司老板有时会感到无聊，就会指派秘书去查看某段钩子（从第 $ i $ 个到第 $ j $ 个，包括这两个钩子）上挂着多少件外套。如果不满足老板的这个要求，他会发火并情绪崩溃。

为了减少在老板办公室和衣帽间之间来回奔波的时间，秘书请求你编写一个程序来模拟公司的衣帽间工作情况。

## 输入格式

第一行包含两个整数 $ n $ 和 $ q $，分别表示挂衣架上的钩子总数和请求总数。满足条件为 $ 1 \le n \le 10^9 $ 和 $ 1 \le q \le 10^5 $。接下来的 $ q $ 行按时间顺序排列着请求。类型为 " $ 0 $ $ i $ $ j $ "（其中 $ 1 \le i \le j \le n $）的是老板的请求。输入至少包含一个老板的请求。其他情况下，输入中包含一个不超过 $ 10^9 $ 的正整数，表示员工的标识符。一个员工标识符在请求列表中出现的奇数次表示他到达，偶数次表示他离开。所有员工的标识符都是唯一的。每当有员工到来时，总有一个空闲的钩子可供使用。

## 输出格式

对于输入中的每一个老板请求，输出一行，表示从第 $ i $ 个钩子到第 $ j $ 个钩子（包括这两个钩子）之间所挂外套的数量。

 **本翻译由 AI 自动生成**

## 样例

### 样例输入 #1

```text
9 11
1
2
0 5 8
1
1
3
0 3 8
9
0 6 9
6
0 1 9
```

### 样例输出 #1

```text
2
3
2
5
```

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：CF74D Hanger

- 作者：zhangyuhaoaa（UID 968235）
- 发布时间：2026-06-25 20:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/7nnwh0kr

## 题目描述

每一次操作，找到最靠右的连续 `0` 长度最长的一个区间，将它的中点变成 `1`，然后询问一个区间内的 `1` 的数量。

## 思路

发现是是单点修改，区间查询，考虑动态开点线段树。

找到最长的 `0` 的区间是一个经典的问题，维护右边连续的 `0` 的区间，左边连续的 `0` 的区间和中间的区间，然后就可以 `pushup` 了，最后存下来每一个值的位置，然后就做完了。

注意长度相同的要找最靠右边的那一个。

[双倍经验](https://www.luogu.com.cn/problem/P3968)

## 代码

```cpp
// Problem: E. 05_E 挂衣架
// Contest: Hydro
// URL: https://acjudge.com/d/NFLS/p/232?tid=6a3a0ec13b301580c84adc4b
// Memory Limit: 256 MB
// Time Limit: 4000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>
#define int long long
#define endl "\n"
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);

using namespace std;

const int P = 998244353;
const int INF = 0x3f3f3f3f3f3f3f3f;

const int maxn = 1e6 + 5;

struct Tree {
	#define mid ((l + r) >> 1)
	struct node {
		int ls, rs, l, r;
		int sum, maxx, lmax, rmax, mi;
	};
	node tr[maxn];
	int cnt = 0;
	void pushup(int rt) {
		int lson = tr[rt].ls, rson = tr[rt].rs;
		tr[rt].sum = tr[lson].sum + tr[rson].sum, tr[rt].maxx = 0;
		(tr[lson].lmax == tr[lson].r - tr[lson].l + 1 ? tr[rt].lmax = tr[lson].lmax + tr[rson].lmax : tr[rt].lmax = tr[lson].lmax); 
		(tr[rson].rmax == tr[rson].r - tr[rson].l + 1 ? tr[rt].rmax = tr[rson].rmax + tr[lson].rmax : tr[rt].rmax = tr[rson].rmax);
		if (tr[rson].maxx > tr[rt].maxx) tr[rt].maxx = tr[rson].maxx, tr[rt].mi = tr[rson].mi;
		if (tr[lson].rmax + tr[rson].lmax > tr[rt].maxx) tr[rt].maxx = tr[lson].rmax + tr[rson].lmax, tr[rt].mi = (tr[rt].r + tr[rt].l) / 2 - tr[lson].rmax + 1 + tr[rt].maxx / 2;
		if (tr[lson].maxx > tr[rt].maxx) tr[rt].maxx = tr[lson].maxx, tr[rt].mi = tr[lson].mi;
	}
	void build(int rt, int l, int r) {
		tr[rt].sum = 0, tr[rt].maxx = tr[rt].lmax = tr[rt].rmax = r - l + 1;
		tr[rt].mi = (l + r + 1) / 2, tr[rt].l = l, tr[rt].r = r;
	}
	int query(int rt, int L, int R) {
		int l = tr[rt].l, r = tr[rt].r, lson = tr[rt].ls, rson = tr[rt].rs;
		if (L <= l && r <= R) return tr[rt].sum;
		int sum = 0;
		if (lson != 0 && L <= mid) sum += query(lson, L, R);
		if (rson != 0 && mid < R) sum += query(rson, L, R);
		return sum;
	}
	void update(int rt, int x, int y) {
		int l = tr[rt].l, r = tr[rt].r;
		if (l == r) {
			tr[rt].lmax = tr[rt].rmax = tr[rt].maxx = 1 - y;
			tr[rt].sum = y;
			return ;
		}
		if (tr[rt].ls == 0) build(++ cnt, l, mid), tr[rt].ls = cnt;
		if (tr[rt].rs == 0) build(++ cnt, mid + 1, r), tr[rt].rs = cnt;
		if (x <= mid) update(tr[rt].ls, x, y);
		if (mid < x) update(tr[rt].rs, x, y);
		pushup(rt);
	}
	#undef  mid
} T;

int n, q;
map<int, int> mp;

signed main() {
  //system("fc .out .out");
  //freopen(".in","r",stdin);
  //freopen(".out","w",stdout);
  fst;
	
	cin >> n >> q;
	T.build(++ T.cnt, 1, n);
	while (q -- ) {
		int op; cin >> op;
		if (op == 0) {
			int l, r; cin >> l >> r;
			cout << T.query(1, l, r) << endl;
		} else {
			if (mp[op] == 0) mp[op] = T.tr[1].mi, T.update(1, T.tr[1].mi, 1);
			else T.update(1, mp[op], 0), mp[op] = 0;
		}
	}
	
  return 0;
}


```

---

### 题解 2：题解：CF74D Hanger

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-06-24 14:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/eulufogu

第一眼：什么题这么难？  
第二眼：什么题这么简单？
## 思路
用 `set` 维护每一个空的区间，用大顶堆维护每个区间的长度和左端点，并且记录每一件的衣服放在哪个位置。

对于加点（放衣服），这个区间一定是堆顶，把它劈成两半，在堆和 `set` 中暴力修改就行了。

对于删点（拿衣服），找到衣服的位置，在 `set` 里暴力查找出左右两个空区间，如果说放衣服的位置和这两个区间能拼在一起，就合并。  
至于大顶堆，可以延迟删除。在另外一个大顶堆里维护要删的元素，每次如果两个堆堆顶一样，就删掉。

最后要有个树状数组维护区间内挂衣架的情况。

:::success[代码]
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
#define fir first
#define sec second
const int P = 998244353;
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 1e5 + 10, M = 1e6 + 10;
int n,T;
unordered_map<int,int> tr,vis;
priority_queue<pair<int,int>> q,dl;
set<pair<int,int>> st;
inline void add(int x,int k) {//树状数组
	for(;x<=n;x+=x&-x) tr[x]+=k;
}
inline int ask(int x) {
	int res=0;
	for(;x;x-=x&-x) res+=tr[x];
	return res;
}
signed main() {
	fst;
	cin>>n>>T;
	q.push({n,1});
	st.insert({1,n});
	while(T--) {
		int x;
		cin>>x;
		if(x) {
			if(!vis[x]) {//放衣服
				while(!dl.empty()&&q.top()==dl.top()) {//延迟删除
					q.pop(),dl.pop();
				}
				int l=q.top().sec,len=q.top().fir,r=l+len-1,mid=(l+r+1)/2;//mid 是应该放的位置
				q.pop();
				add(mid,1);//修改
				vis[x]=mid;
				auto it=st.lower_bound(pair<int,int>(l,0));
				st.erase(it);
				if(mid-1>=l) {//相当于 ODT 的 split
					st.insert({l,mid-1});
					q.push({(mid-1)-l+1,l});
				}
				if(mid+1<=r) {
					st.insert({mid+1,r});
					q.push({r-(mid+1)+1,mid+1});
				}
			}
			else {//拿衣服
				int pos=vis[x];
				add(pos,-1);//修改
				vis[x]=0;
				int l=pos,r=pos;
				auto it=st.lower_bound(pair<int,int>(pos,0));
				if(it!=st.end()&&it->fir==pos+1) {//左边能拼
					int L=it->fir,R=it->sec;
					r=R;
					st.erase(it);
					dl.push({R-L+1,L});//延迟删
				}
				it=st.lower_bound(pair<int,int>(pos,0));
				if(it!=st.begin()) {
					it--;
					if(it->sec==pos-1) {//右边能拼
						int L=it->fir,R=it->sec;
						l=L;
						st.erase(it);
						dl.push({R-L+1,L});
					}
				}
				st.insert({l,r});//[l,r] 是新区间
				q.push({r-l+1,l});
			}
		}
		else {
			int l,r;
			cin>>l>>r;
			cout<<ask(r)-ask(l-1)<<endl;//询问
		}
	}
	return 0;
}


```
:::

---

### 题解 3：题解：CF74D Hanger

- 作者：zhoujiefu（UID 378915）
- 发布时间：2026-06-22 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/osp2928h

显然，写平衡树是愚蠢的，pbds 是笔者不会的，因此这里给出一个 `set` 加树状数组做法。

考虑为什么不能直接维护空位置。因为值域太大。考虑能不能离散化，发现不能，因为我们并不知道一个人会把衣服挂在哪里。因此我们考虑跑两次，第一次把位置跑出来，离散化，第二遍用树状数组模拟维护这个过程。

考虑用 `set` 维护占用的位置和当前连续区间，其中区间重定义为长度为第一关键字，位置为第二关键字。添加的时候，最长的区间就是 `set` 的第一个元素。删除的时候，在维护位置的 `set` 中找到它的前驱和后继就可以合并区间了。

找到位置后离散化，之后问题变为了单点加，单点减，区间求和，且值域不大，树状数组维护即可。

```cpp
#include<bits/stdc++.h>
#ifndef __linux__
#define gc getchar
#define pc putchar
#else
#define gc getchar_unlocked
#define pc putchar_unlocked
#endif
#define ll long long
#define i128 __int128
#define ull unsigned long long
#define ui unsigned int
#define pii pair<int,int>
#define pll pair<ll,ll>
#define pull pair<ull,ull>
#define db double
#define ld long double
#define fi first
#define se second
#define vi vector<int>
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define per(i,a,b) for(int i=a;i>=b;--i)
#define debug(x) cerr<<#x<<'='<<x<<'\n'
using namespace std;
namespace IO{
    template<typename T>
    inline void read(T &x){
        x=0;bool f=1;
        char c=gc();
        while(c<'0'||c>'9'){if(c=='-')f=0;c=gc();}
        while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+(c^48),c=gc();
        x=f?x:-x;
    }
    template<typename T>
    void write(T x){
        if(x<0) pc('-'),x=-x;
        if(x>9) write(x/10);
        pc(x%10+'0');
    }
    inline void read(char &x){while(isspace(x=gc()));}
    inline void read(string &x){
        x.clear();
        char c=gc();
        while(isspace(c)&&c!=EOF) c=gc();
        while(!isspace(c)&&c!=EOF) x.push_back(c),c=gc();
    }
    inline void write(char x){pc(x);}
    inline void write(string x){for(auto c:x) pc(c);}
};using namespace IO;
const int N=1e5+5;
int n,q,tot;
int b[N<<1];
unordered_map<int,int>vis;
struct cmp{
    inline bool operator()(const pii &a,const pii &b)const{
        if(a.se-a.fi!=b.se-b.fi) return a.se-a.fi>b.se-b.fi;
        return a.se>b.se;
    }
};
struct node{
    int op,x,y;
}a[N];
inline int getv(int x){return lower_bound(b+1,b+tot+1,x)-b;}
struct BIT{
    int c[N<<1];
    inline int lb(int x){return x&-x;}
    inline void add(int x,int k){for(;x<=tot;x+=lb(x))c[x]+=k;}
    inline int ask(int x){int ans=0;for(;x;x-=lb(x))ans+=c[x];return ans;}
    inline int ask(int l,int r){return ask(r)-ask(l-1);}
}bit;
signed main(){
    read(n),read(q);
    set<pii,cmp>s;
    set<int>obj;
    s.insert({1,n});
    rep(i,1,q){
        int x,y;read(x);
        if(!x){
            read(x),read(y);
            a[i]={0,x,y};
        }else{
            if(!vis[x]){//加入
                int l=(*s.begin()).fi,r=(*s.begin()).se;
                s.erase({l,r});
                int p=(l+r+1)>>1;
                if(p>l) s.insert({l,p-1});
                if(p<r) s.insert({p+1,r});
                obj.insert(p);
                a[i]={1,p,x},vis[x]=p;
            }else{//删除
                int pre=0,nxt=n+1,p=vis[x];
                auto it=obj.lower_bound(p);
                if(it!=obj.begin()) pre=*prev(it);
                if(next(it)!=obj.end()) nxt=*next(it);
                int l1=pre+1,r1=p-1,l2=p+1,r2=nxt-1;
                obj.erase(p),s.erase({l1,r1}),s.erase({l2,r2});
                if(l1<=r2) s.insert({l1,r2});
                vis[x]=0,a[i]={2,p,0};
            }
        }
    }
    rep(i,1,q){
        if(!a[i].op) b[++tot]=a[i].x,b[++tot]=a[i].y;
        else if(a[i].op==1) b[++tot]=a[i].x;
    }
    sort(b+1,b+tot+1);
    tot=unique(b+1,b+tot+1)-b-1;
    rep(i,1,q){
        if(!a[i].op) a[i].x=getv(a[i].x),a[i].y=getv(a[i].y);
        else a[i].x=getv(a[i].x);
    }
    rep(i,1,q){
        if(!a[i].op) write(bit.ask(a[i].x,a[i].y)),pc('\n');
        else if(a[i].op==1) bit.add(a[i].x,1);
        else bit.add(a[i].x,-1);
    }
    return 0;
}
```

---

### 题解 4：qwqqaq

- 作者：LA1cIFf0yxOR（UID 320423）
- 发布时间：2024-02-29 11:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dk4f1zdp

## 题意

有一个长为 $n$ 的数组，有三种操作：

1. 查询一段区间的正数的数量；
2. 把值为 $x$ 的位置值修改为 $0$；
3. 对于所有 $0$ 的连续段，从中选出最长的一个，并把中间的位置（如果长度为偶数则修改偏右的那个）改为 $x$；

对于每一个 $x$ 的后两种操作是交替出现的。

## 题解

对于每一个 $x$ 记录它所在的位置。另外再记录 $0$ 的连续段都有哪些。

每次 $1$ 操作相当于查询区间内有多少个 $0$ 的连续段再减一，$2$ 操作相当于把两个区间合并，$3$ 操作相当于把一个区间分成两半。

区间的分裂和合并可以用平衡树维护。

---

