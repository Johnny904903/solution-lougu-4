# AT_arc205_d [ARC205D] Non-Ancestor Matching

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心, 树形 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc205_d

## 题目描述

给定一棵有 $N$ 个顶点的有根树，顶点编号为 $1$ 到 $N$。顶点 $1$ 是根节点，顶点 $i$ 的父节点为 $p_i$（$2 \le i \le N$，$1\le p_i < i$）。最初，所有顶点均被染为白色。

你可以执行如下操作任意多次（包括零次）：

- 选择一对整数 $(u,v)$，满足以下所有条件：
    - $1\le u < v \le N$
    - 顶点 $u$ 和 $v$ 都是白色。
    - $u$ 不是 $v$ 的祖先。

- 将顶点 $u$ 和 $v$ 染为黑色。

这里，$u$ 不是 $v$ 的祖先，表示无论你对 $v$ 向上传递到父节点多少次，都无法到达 $u$。

请你在合适的操作顺序下，计算你最多可以执行多少次操作。

有 $T$ 组测试数据，请你求出每组的答案。

## 输入格式

输入按如下格式给出：

> $T$
> 
> $\text{case}_1$
> 
> $\text{case}_2$
> 
> $\vdots$
> 
> $\text{case}_T$

每组测试数据 $\text{case}_i$ 格式如下：

> $N$
> 
> $p_2$ $p_3$ $\ldots$ $p_N$

## 输出格式

输出 $T$ 行。

第 $i$ 行（$1\le i\le T$）输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
4
6
1 2 2 2 5
7
1 2 3 4 5 6
7
1 2 3 4 2 4
12
1 1 2 2 2 4 4 4 7 7 7
```

### 样例输出 #1

```text
2
0
2
5
```

## 提示

### 示例解释 1

考虑第一个测试用例。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc205_d/c58c3628ed52e13853f421d3eb0c227411582703af29261db44648c17baa3c45.png)

你可以如下进行两次操作：

- 选择 $(u,v)=(3,5)$，将顶点 $3$ 和 $5$ 染成黑色。
- 选择 $(u,v)=(4,6)$，将顶点 $4$ 和 $6$ 染成黑色。

无法进行超过两次的操作，因此第一行输出 $2$。

### 数据范围

- $1\le T\le 5\times 10^4$
- $2\le N\le 5\times 10^5$
- $1\le p_i < i$
- 所有测试用例的 $N$ 之和不超过 $5\times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：RainRecall（UID 761125）
- 发布时间：2025-09-08 18:48
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/jkeixhov

考虑根节点的所有子树，如果没有子树的大小大于所有子树大小的和的一半，那么子树之间显然可以两两配对，否则我们发现这个最大的子树和其它的配对完还有剩余，于是我们考虑递归求解。

具体地，我们维护一个变量 $x$，表示当前子树外有多少未配对的点，这些点显然可以参与这棵子树的配对，然后从根节点开始执行以下贪心匹配过程：

- 如果 $x>0$，可以将当前根节点与子树外的一个匹配，答案加一，$x$ 减一。

- 设当前节点的子树大小分别为 $s_1,s_2,\dots,s_k$，如果存在 $s_i>\frac{1}2(x+\sum\limits_{j\neq i}s_j)$，那么无法完全匹配，递归至 $s_i$ 对应子树求解，将 $x$ 增加 $\sum\limits_{j\neq i}s_j$。

- 否则可以完全匹配，把答案添加 $\frac{1}2(x+\sum s_i)$，终止整个过程。

至此，我们可以在 $O(n)$ 的复杂度内解决问题。

```cpp
#include<bits/stdc++.h>
#define N 500005
using namespace std;
int T,n,siz[N],x,ans;
vector<int>e[N];
void dfs(int u){
	siz[u]=1;
	for(int v:e[u])dfs(v),siz[u]+=siz[v];
}
void dfs2(int u){
	if(x)++ans,--x;
	int f=0;
	for(int v:e[u]){
		if(siz[v]>(siz[u]-1+x)/2)f=1,x+=siz[u]-1-siz[v],dfs2(v);
	}
	if(!f)ans+=(siz[u]-1+x)/2;
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n;x=0;ans=0;
		for(int i=1;i<=n;++i)e[i].clear();
		for(int i=2;i<=n;++i){
			int p;cin>>p;
			e[p].push_back(i);
		}
		dfs(1);dfs2(1);
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-09-08 22:34
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/h61vyor6

我超，[原](https://www.luogu.com.cn/problem/CF1914F)。

~~ARC205 洛谷还没搬，[题解](https://www.luogu.com.cn/article/cr1ksewq)就先发这题了。~~

搬了，嘟嘟嘟。

---

把每个点子树大小算出来是容易的。

首先根节点是用不了的，那么考虑其所有子节点，容易有如下分讨：

+ 如果子节点中最大的一个其大小比其他所有子树加起来来的小，那么容易发现一定存在方法使得所有点两两配对。当然总点数奇数除外。
+ 否则我们可以先把其他点扔进来配对，相当于对于这个最大的子树上 ban 掉若干个点，贡献可以直接算掉。此时就可以把问题缩小到子树上考虑，递归处理即可。

贪心的想，要 ban 点的时候肯定优先 ban 大的子树内的点，容易发现以这个为基准进行分讨没有影响。

因为实际构造中如果 ban 多了调整会让大小差距不超过 $1$ 的。所以是一样的。

做完了啊，其实感性的发现构造方案是可以调整出来的就秒了吧。

虽然但是我觉得构造这个方案好像非常困难 /lengh

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int read(){
    int sum=0,fish=1;
    char c=getchar();
    while((c<'0'||c>'9')&&c!='-')c=getchar();
    if(c=='-')fish=-1,c=getchar();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=getchar();
    return sum*fish;
}
void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
vector<int>ve[500005];
int siz[500005];
void dfs(int x){
    siz[x]=1;
    for(int i=0;i<ve[x].size();i++)
    dfs(ve[x][i]),siz[x]+=siz[ve[x][i]];
}
int ans;
void ret(int x,int flc){
    if(flc)flc--;
    int sum=0,mx=0,id=0;
    for(int i=0;i<ve[x].size();i++){
        sum+=siz[ve[x][i]];
        if(mx<siz[ve[x][i]])
        mx=siz[ve[x][i]],id=ve[x][i];
    }
    if(sum-mx<mx-flc){
        ans+=sum-mx;
        flc+=sum-mx;
        ret(id,flc);
    }else ans+=(sum-flc)/2;
}
void solve(){
    int n;
    cin>>n;
    ans=0;
    for(int i=1;i<=n;i++)
    ve[i].clear(),siz[i]=0;
    for(int i=2;i<=n;i++){
        int x;
        cin>>x;
        ve[x].push_back(i);
    }
    dfs(1);
    ret(1,0);
    cout<<ans<<'\n';
}
signed main(){
    int t=1;
    cin>>t;
    while(t--)solve();
    return 0;
}
```

---

### 题解 3：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-29 07:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yc0tg3dc

## Solution

对于一个点的所有子树，两个不在同一子树点可以配对。

记所有子树大小为 $a_1,a_2,\dots,a_k$。记其中最大值为 $mx$，有以下结论：

- $mx\le \frac{\sum a_i}{2}$，最多操作次数为 $\lfloor\frac{\sum a_i}{2}\rfloor$，可以操作到无法操作为止，剩 $0$ 或 $1$ 个。
- $mx>\frac{\sum a_i}{2}$，不能完全取完，需要借助别的点配对。

第二条是显然的，第一条可以数学归纳法证明。

一个点只能和其子树外且不是其祖先的点配对，因此我们维护这些点中没有被配对的点 $c$，然后判断条件变为 $mx\le \frac{c+\sum a_i}{2}$。若不满足条件，就把当前没配成的点全加入 $c$，递归子树。

**[Code By CommandSR (uid 844860)](https://atcoder.jp/contests/arc205/submissions/78748338)**

---

### 题解 4：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：Solwek（UID 684960）
- 发布时间：2025-09-07 08:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0d64br5y

考虑神秘的贪心。

首先你会发现，同一深度的肯定是能随便删的，但是不同深度的不一定能删，那就考虑维护一个堆，深度从大到小排序，一开始把叶子扔进去，每次取两个出来删掉，如果有节点成为了新的叶子，那就把这个节点也扔进去。

这样子操作可以让这个堆里面任意两个都能匹配，因为深度从大到小，所以这样一定是最优的。

时间复杂度为 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=500010;
int fa[N],sz[N],vis[N],dep[N];
struct node{
	int u,dep;
	bool operator <(const node &cmp)const{
		return cmp.dep>dep;
	}
};
priority_queue<node>q;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int T;
	cin>>T;
	while(T--){
		int n;
		cin>>n;
		for(int i=2;i<=n;i++)
			cin>>fa[i],sz[fa[i]]++,dep[i]=dep[fa[i]]+1;
		for(int i=1;i<=n;i++)
			if(!sz[i]){
				q.push({i,dep[i]});
				vis[i]=1;
			}
		int ans=0;
		while(q.size()>=2){
			int x=q.top().u;q.pop();
			int y=q.top().u;q.pop();
			ans++;
			x=fa[x];y=fa[y];
			sz[x]--;
			if(!sz[x])q.push({x,dep[x]}),vis[x]=1;
			sz[y]--;
			if(!sz[y])q.push({y,dep[y]}),vis[y]=1;
		} 
		cout<<ans<<'\n';
		for(int i=1;i<=n;i++)sz[i]=fa[i]=vis[i]=0;
		while(!q.empty())q.pop(); 
	}
	return 0;
}
```

---

### 题解 5：[ARC205D] Non-Ancestor Matching 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-09-08 08:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5lzpg3bz

赛时没打这场 **ABC**。

设 $u$ 的重儿子是 $son_u$，以 $u$ 为根的子树为 $tr_u$，$tr_u$ 的大小是 $sz_u$，$tr_u$ 中最多能选出 $dp_u$ 个点对。定义点 $u$ 是好的，当且仅当 $sz_{son_u} \le \lfloor \frac{sz_u - 1}{2} \rfloor$。接下来分点 $u$ 是不是好的分类讨论：

- 若点 $u$ 是好的：显然有 $dp_u = \lfloor \frac{sz_u - 1}{2} \rfloor$。
- 若点 $u$ 不是好的：我们尝试让 $u$ 成为好的。具体地，我们可以在 $tr_{son_u}$ 中先选取一些点对，并且从 $tr_{son_u}$ 中删去这些点，使得 $sz_{son_u}$ 减小，从而使点 $u$ 成为好的。在 $tr_{son_u}$ 中最多可以选取 $dp_{son_u}$ 个点对，所以 $sz_{son_u}'$ 的最小值是 $sz_{son_u} - 2dp_{son_u}$。若 $(sz_{son_u}')_{\min} \le sz_u - 1 - sz_{son_u}$，则说明我们可以让 $u$ 成为好的，$dp_u = \lfloor \frac{sz_u - 1}{2} \rfloor$；否则 $dp_u = dp_{son_u} + (sz_u - 1 - sz_{son_u})$，含义显然。

答案是 $dp_1$，时间复杂度 $O(n)$。

[提交记录](https://atcoder.jp/contests/arc205/submissions/69157362)。

---

### 题解 6：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：leixinranYY（UID 1244772）
- 发布时间：2026-01-24 19:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4bs6alhe

## 思路

有一种更容易理解的 $O(n\log n)$ 的贪心做法，就是把每一个叶子节点都塞到一个堆里面，按他们的深度从大到小排序，每次取出两个节点，如果删掉这两个节点后，他们的父节点也成为了叶子节点，那么就继续塞到堆里面（其实就是模拟题意）。

这种思路是贪心的思路，为什么是正确的？首先，我们不难发现任意取两个叶子节点，他们一定是可以删除（染色）的，其次，删除节点后可能会产生新的叶子节点，这个节点也可以与其他叶子节点配对删除。

那么为什么要按照深度从大到小排序？原因是为了使删除的节点更多，我们肯定是从最深的叶子节点开始删除，从下往上一直删，直到只剩下一个或更少的叶子节点。

易错点只有一个：如果取出来的两个点的父亲相同，只能加进去一个，否则样例第一个会输出 $3$。

## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
#define pii pair<int,int>
using namespace std;
const int N=5e5+10;
int cnt[N],n,d[N],f[N];
void solve() {
	cin>>n;
	for(int i=1;i<=n;i++) cnt[i]=d[i]=f[i]=0;
	for(int i=2;i<=n;i++) {
		cin>>f[i];
		cnt[f[i]]++;
		d[i]=d[f[i]]+1;
	}
	priority_queue <pii> q;
	for(int i=1;i<=n;i++) {
		if(!cnt[i]) {
			q.push({d[i],i});
		}
	}
	int res=0;
	while((int)q.size()>=2) {
		res++;
		int p1=q.top().second; q.pop();
		int p2=q.top().second; q.pop();
//		cout<<"out : "<<p1<<"\n";
//		cout<<"out : "<<p2<<"\n";
		int f_p1=f[p1],f_p2=f[p2];
		cnt[f_p1]--,cnt[f_p2]--;
		if(f_p1==f_p2 && !cnt[f_p1]) q.push({d[f_p1],f_p1});
		else {
			if(!cnt[f_p1]) q.push({d[f_p1],f_p1})/*,cout<<"in : "<<f_p1<<'\n'*/;
			if(!cnt[f_p2]) q.push({d[f_p2],f_p2})/*,cout<<"in : "<<f_p2<<'\n'*/;
		}
	}
	cout<<res<<'\n';
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int T; cin>>T;
	while(T--) solve();
	return 0;
}
```

---

### 题解 7：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：george0929（UID 377969）
- 发布时间：2025-09-26 22:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f80cmiw5

考虑一个基本贪心模型，有 $n$ 堆石子，每次选两堆石子各取走一个，最多取多少次。

这个问题是简单的，使用优先队列维护每堆石子个数，每次选石子数最大的两堆即可。

回到这道题，首先 $1$ 没有任何用处，把 $1$ 删掉，然后原树分裂成了若干子树，考虑选点的 $\text{LCA}=1$ 的情况，其实就回到了上面的贪心模型。

贪完了后，显然只有一个子树有剩余，递归到这个子树解决子问题即可，但是我们刚才的贪心可能已经删掉了剩余子树的部分节点。

具体地，我们需要解决的子问题是：子树 $u$ 先随便删掉 $k$ 个点后的答案。

首先 $u$ 没用，把 $u$ 删掉，然后在 $u$ 的所有子树里面每次选择大子树删除即可。

注意我们删除 $u$ 的某子树内部点的时候，无需关心删除的到底是哪个点，因为这对我们本层递归答案没有影响，应放到下一层递归考虑。

贪完了再递归下去，以此类推。

简单分讨可以证明先进行两点 $\text{LCA}$ 靠上的操作一定不劣，因此递归解决问题是正确的。

如果删 $k$ 个点直接优先队列维护，复杂度会退化为 $O(n^2\log n)$，因此我们可以二分优先队列最后出队的值，然后批量操作。总复杂度 $O(n\log n)$（下面的代码是这个做法）。

但是我是奶龙，因为如果存在一个子树的大小大于其余所有子树大小的和，可以直接返回所有子树大小和除以二下取整，因此我们只需要递归子树大小不超过所有点一半的子问题，直接暴力做即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,sz[500005],cnt[500005];
vector<int> V[500005];
void dfs(int u){
	sz[u]=1;
	cnt[u]=0;
	for(int v:V[u]){
		dfs(v);
		sz[u]+=sz[v]; 
	}
}
int calc(int u,int t){
	if(!V[u].size()) return 0;
	int tmp=t;
	if(t) t--;
	int res=0;
	priority_queue<pair<int,int>> Q;
	vector<pair<int,int>> P;
	vector<int> S;
	P.push_back({0,0}),S.push_back(0);
	int deg=(int)V[u].size();
	for(int v:V[u]){
		P.push_back({sz[v],v});
	}
	S.resize(P.size());
	sort(P.begin(),P.end());
	for(int i=1;i<=deg;i++) S[i]=S[i-1]+P[i].first;
	int l=1,r=deg,pos=deg;
	while(l<=r){
		int mid=(l+r)/2;
		if(S[deg]-S[mid-1]-P[mid].first*(deg-mid+1)<=t){
			pos=mid;
			r=mid-1;
		}else{
			l=mid+1;
		}
	}
	t-=S[deg]-S[pos-1]-P[pos].first*(deg-pos+1);
	int ct=0,tar=P[pos].first;
	for(int i=1;i<=deg;i++){
		if(P[i].first>=P[pos].first){
			cnt[P[i].second]+=P[i].first-P[pos].first;
			P[i].first=P[pos].first;
			ct++;
		}
	}
	tar-=t/ct;
	t%=ct;
	for(int i=1;i<=deg;i++){
		if(P[i].first>=tar){
			cnt[P[i].second]+=P[i].first-tar;
			P[i].first=tar;
			if(t){
				cnt[P[i].second]++;
				P[i].first--;
				t--;
			}
		}
	}
	for(auto i:P){
		if(i.first) Q.push(i);
	}
//	if(t){
//		cout<<u<<"\n";
//	}
//	assert(!t);
	while(t){
		auto x=Q.top();
		Q.pop();
		x.first--;
		cnt[x.second]++;
		if(x.first) Q.push(x);
		t--;
	}
	while((int)Q.size()>=2){
		auto x=Q.top();
		Q.pop();
		auto y=Q.top();
		Q.pop();
		x.first--;
		y.first--;
		cnt[x.second]++;
		cnt[y.second]++;
		res++;
		if(x.first) Q.push(x);
		if(y.first) Q.push(y); 
	}
	while(!Q.empty()) Q.pop();
	for(int v:V[u]){
		if(cnt[v]<sz[v]) res+=calc(v,cnt[v]);
	}
//	cout<<u<<" "<<tmp<<" "<<res<<"\n";
	return res;
}
void solve(){
	cin>>n;
	for(int i=2;i<=n;i++){
		int pi;
		cin>>pi;
		V[pi].push_back(i);
	}
	dfs(1);
	cout<<calc(1,0)<<"\n";
	for(int i=1;i<=n;i++) V[i].clear();
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int T;
	cin>>T;
	while(T--) solve();
} 
```

---

### 题解 8：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：zhoumurui（UID 305928）
- 发布时间：2025-09-16 18:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vv615ulm

### 题面展示

给一个 $n$ 个节点的树。你可以进行一次操作：选择两个未被标记的点 $i,j$，使得 $i,j$ 互不是对方的祖先，然后标记这两个点。

问你最多可以进行多少次操作。

### 解题思路

令 $f_i$ 表示以 $i$ 为根的子树内最多能标记掉多少个点。

叶子结点的答案显然是 $0$。

考虑如何转移。对于一个节点 $u$，显然可以让它的所有儿子 $v$ 的子树内都标记掉 $f_v$ 个点。

在这样的基础上，每棵子树上都会剩下一些点。具体地，对于 $u$ 的儿子 $v$，$v$ 的子树会剩余 $siz_v - f_v$ 个点。

对于 $u$ 的儿子 $v$ 和 $w$，$v$ 子树内的任何一个剩余点和 $w$ 子树内的任何一个剩余点可以配对并标记掉。

令 $u$ 的所有儿子 $v$ 的 $siz_v - f_v$ 组成的序列从小到大排序后为 $a_1,a_2,\dots,a_k$，这些数的和为 $m$。

那么相当于问：进行一次操作可以选择两个正数令其都减一，最小化最后两个数的和。

- 当 $a_k \le \lfloor m/2\rfloor$，那么当 $m$ 是奇数是，答案是 $1$；当 $m$ 是偶数时，答案是 $0$。

解释：归纳。

当 $m=0$ 或 $m=1$ 时显然。

假设 $m<m_0$ 时都成立，考察 $m=m_0$ 时成不成立。

让 $a_{k-1}$ 和 $a_k$ 都减一，然后给数组重新排序。这之后，要么只剩 $\le 1$ 个数了，要么依然满足末项不大于总和的一半，证毕。

- 当 $a_k > \lfloor m/2\rfloor$，答案为 $m-a_k$。

解释：显然前 $k-1$ 个数都和 $a_k$ 兑掉是最优的。

然而还没做完。我们认为留下来 $m-a_k$ 个数不用太亏了。

考虑我们在处理 $a_1,\dots,a_k$ 这个数列之前，已经将一些处在子树内的数对标记了。

假设在 $u$ 的儿子 $v$ 的子树里有两个点 $a,b$ 被在前一步标记了，且 $u$ 的另外一个儿子 $w$ 的子树里有两个节点 $c,d$ 没被选上。

那么可以把 $(a,b)$ 这一次操作反悔掉。改为操作 $(a,c)$ 和 $(b,d)$，这样答案会增加。

很容易处理出有多少个这样的数对可以用来给 $w$ 的子树里剩下的树拆，这样这个树形 DP 就解决了。

### 核心代码展示

```cpp
int n;
vector<int> e[500005];
int f[500005],siz[500005];
void dfs(int u){
    f[u]=0,siz[u]=1;
    vector<pair<int,int> > vec;
    int sum=0;
    for (int v:e[u]){
        dfs(v);
        siz[u]+=siz[v];
        f[u]+=f[v];
        vec.push_back({siz[v]-f[v],f[v]});
        sum+=siz[v]-f[v];
    }
    if (vec.size()==0)return;
    int temp=f[u];
    sort(vec.begin(),vec.end());
    temp-=vec.back().second;
    if (vec.back().first*2<=sum){
        f[u]+=sum-(sum&1);
    }
    else{
        f[u]+=2*(sum-vec.back().first),vec.back().first-=sum-vec.back().first;
        int tt=min(temp,vec.back().first);
        f[u]+=tt-(tt&1);
    }
}
void solve(){
    cin>>n;
    for (int i=1;i<=n;i++)e[i].clear();
    for (int i=2;i<=n;i++){
        int u;cin>>u;
        e[u].push_back(i);
    }
    dfs(1);
    cout<<f[1]/2<<"\n";
}
```

---

### 题解 9：[ARC205D] Non-Ancestor Matching 题解

- 作者：wwqwq（UID 669919）
- 发布时间：2025-09-10 23:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d0aqgmit

首先有一个很显然但是有用的话，就是如果一个子树内可以进行 $x$ 次操作，那么这个子树内也可以只进行 $[0,x-1]$ 次操作。

用 $\operatorname{dfs}$，设 $\operatorname{dfs(u)}$ 返回值为在根为 $u$ 的子树，那么最终答案为 $\operatorname{dfs(1)}$，接下来考虑如何计算。

设 $\operatorname{sons_u}$ 为节点 $u$ 的儿子集合，$\operatorname{siz_u}$ 为以节点 $u$ 为根的子树大小。$\operatorname{zson}$ 为 $u$ 的重儿子，$\operatorname{Max}$ 为 $\operatorname{siz_{zson}}$，$\operatorname{sum}=\operatorname{siz_u} - 1$。

对于一棵以 $u$ 为根的子树：
1. 如果 $\operatorname{Max} \leq \operatorname{sum} - \operatorname{Max}$，那么一定有一种方式可以对这棵子树操作 $\lfloor \dfrac{\operatorname{sum}-1}{2} \rfloor$ 次。
2. 递归进入 $\operatorname{zson}$，求出 $\operatorname{dfs(zson)}$，记作 $\operatorname{res}$。 如果 $\operatorname{Max} - 2 \times \operatorname{res} \leq \operatorname{sum} - \operatorname{Max}$，那么我们就可以先对以 $\operatorname{zson}$ 为根的子树操作一定次数，操作后可以达到第一种情况，所以返回 $\lfloor \dfrac{\operatorname{sum}-1}{2} \rfloor$。否则操作次数仍然只能被 $\operatorname{zson}$ 限制，那么 $\operatorname{res}$ 次操作肯定是全要用的，返回 $\min(\operatorname{Max}-2\times \operatorname{res},\operatorname{sum}-\operatorname{Max})+\operatorname{res}$。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long
#define endl '\n'

int T, n, siz[500005];
vector <int> sons[500005];
void siz_(int u) {
	siz[u] = 1;
	for (int i = 0; i < sons[u].size(); i++) {
		int v = sons[u][i];
		siz_(v); siz[u] += siz[v];
	}
}
int dfs(int u) {
	int sum = siz[u] - 1, Max = 0, zson;
	for (int i = 0; i < sons[u].size(); i++) {
		int v = sons[u][i];
		if (Max < siz[v]) Max = siz[v], zson = v;
	}
	if (!sons[u].size()) return 0;
	if (Max > sum - Max) {
		int res = dfs(zson);
		if (Max - 2 * res <= sum - Max) return (sum / 2);
		else return min(Max - res, sum - Max + res);
	}
	else return (sum / 2);
}
void solve() {
	cin >> n;
	for (int i = 1; i <= n; i++) 
		sons[i].clear();
	for (int i = 2; i <= n; i++) {
		int u; cin >> u;
		sons[u].push_back(i);
	}
	siz_(1);
	cout << dfs(1) << endl;
}

signed main() {
	std::ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	cin >> T;
	while (T--) solve();
	return 0;
}
```

---

### 题解 10：题解：AT_arc205_d [ARC205D] Non-Ancestor Matching

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-09-08 16:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rvv0ntmn

考虑对于一个子树内，他的根为 $i$。那么根为 $i$ 的各个子树之间是可以随便连接的。他们两两之间肯定不会是对方的祖先，所以必然可以产生贡献。

所以对于一个子树不包括根的大小为 $sz_i$ 那么他的答案上线为 $sz_i - sz_i \bmod 2$。

但是有一种情况使得答案没法达到上线，那就是 $i$ 的其中一个子树大小非常大，导致其他的子树的点跟他连接都连不完。形式上来说，当且仅当 $v$ 是 $i$ 的子节点且 $sz_v > \frac{sz_i}{2}$。

那么我们可以一直循环，每次去找这个子树和最大那个点。然后重复操作，直到找到没有 $sz_v > \frac{sz_i}{2}$ 的情况。

然后在每一次循环的时候计算一下这一层的贡献即可。

```cpp
int n;
vector<int> mp[N];
int siz[N];
void init(int x,int fa){
    siz[x]=1;
    for(auto it:mp[x]){
        if(it==fa) continue;
        init(it,x);
        siz[x] += siz[it];
    }
}int ans ;
void solve(){
    ans = 0;
    cin >> n;
    For(i,1,n) mp[i]. clear();
    For(i,1,n) siz[i] = 0;
    For(i,1,n-1) {
        int p;
        cin >> p;
        mp[p].pb(i+1);
    }init(1,0);//预处理size
    int cnt =0,p =1;
    while(1){
        if(cnt){ans ++ ;cnt --;}
        vi v;for(auto it:mp[p]) v.pb(siz[it]);
        if(em(v)) break;
        int mx=0,mxi=0,sum = 0;
        For(i,0,sz(v)-1)if(v[i] > mx)mx = v[i],mxi = mp[p][i];
        For(i,0,sz(v)-1) sum += v[i];
        if(sum+cnt-mx >= mx){ans += (sum+cnt)/2;break;}
        p = mxi,cnt += sum-mx;
    }cout << ans << endl;
}
```

---

