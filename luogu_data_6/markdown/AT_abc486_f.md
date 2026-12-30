# AT_abc486_f [ABC486F] Increasing Diversity

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心, 二分, 栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc486_f

## 题目描述

$ N $  組の整数の組  $ (A_i,B_i) $  と整数  $ M $  が与えられます。

はじめ、黒板には整数  $ A_i $  が  $ B_i $  個書かれています。次の操作を  $ M $  回以下の好きな回数行うことができます。

- 黒板に書かれている整数を  $ 1 $  つ選び、その値を  $ 1 $  増やす。

最終的に黒板に書かれている整数の種類数としてあり得る値の最大値を求めてください。

 $ T $  個のテストケースが与えられるので、それぞれについて答えを求めてください。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ T $  $ \mathrm{case}_1 $  $ \vdots $  $ \mathrm{case}_T $

各テストケースは以下の形式で与えられる。

> $ N $   $ M $  $ A_1 $   $ B_1 $  $ \vdots $  $ A_N $   $ B_N $

## 输出格式

各テストケースに対する答えを順に改行区切りで出力せよ。

## 样例

### 样例输入 #1

```text
3
3 2
1 2
3 2
8 1
3 4
1 3
2 2
4 1
12 1000000000000000000
1000000000 1000000000
999999999 1000000000
999999998 1000000000
999999997 1000000000
999999996 1000000000
999999995 1000000000
999999994 1000000000
999999993 1000000000
999999992 1000000000
999999991 1000000000
999999990 1000000000
999999989 1000000000
```

### 样例输出 #1

```text
5
4
1414213573
```

## 提示

### Sample Explanation 1

$ 1 $  つ目のテストケースでは、はじめ黒板には  $ 1, 1, 3, 3, 8 $  という  $ 5 $  つの整数が書かれています。

- $ 1 $  を選び  $ 2 $  にする
- $ 3 $  を選び  $ 4 $  にする

という  $ 2 $  回の操作を行うと、最終的に黒板には  $ 2, 1, 3, 4, 8 $  という  $ 5 $  種類の整数が書かれます。これより種類数を多くすることはできないため、  $ 5 $  と出力してください。

 $ 2 $  つ目のテストケースでは、はじめ黒板には  $ 1, 1, 1, 2, 2, 4 $  という  $ 6 $  つの整数が書かれています。例えば  $ 2 $  を選び  $ 3 $  にする操作を  $ 1 $  回行うと、黒板には  $ 1, 2, 3, 4 $  の  $ 4 $  種類の整数が書かれます。これより種類数を多くすることはできないため、  $ 4 $  と出力してください。

### Constraints

- $ 1 \le T \le 2 \times 10^5 $
- $ 1 \le N \le 2 \times 10^5 $
- すべてのテストケースにおける  $ N $  の総和は  $ 2 \times 10^5 $  以下
- $ 1 \le A_i, B_i \le 10^9 $
- $ A_i \ne A_j ~ (i \ne j) $
- $ 0 \le M \le 10^{18} $
- 入力は全て整数

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_abc486_f [ABC486F] Increasing Diversity

- 作者：fragile_cym（UID 532458）
- 发布时间：2026-12-07 13:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8mj5txlo

[AC 记录](https://atcoder.jp/contests/abc486/submissions/81345559)
# 题目大意

黑板上有 $b_i$ 个 $a_i$（$a_i$ 之间互不相等），你可以进行至多 $m$ 次“将某个数加一”，求操作后最大的不同数个数。

数据范围：$1\le n \le 2\times 10^5,1 \le \sum n \le 2\times 10^5,0 \le m \le 10^{18},1 \le a_i,b_i \le 10^9$。

# 分析

称出现两次及以上的数为“过量”的数。

首先说明一个事实：假设 $a<b<c<d$，将 $a \to c,b \to d$ 换成 $a\to d,b\to c$ 代价是一样的。

那么在上面的模型中，$b\to c$ 比 $a\to d$ 一定先考虑才能更优。

所以每两个 $a$ 之间的空隙，一定优先被比他小的最近的“过量”数填充，然后再被更小的填充。

![](https://cdn.luogu.com.cn/upload/image_hosting/9nfnvfxt.webp)

如上图，方框表示一个黑板上写了的数，方框上表示数是多少，方框内表示这个数出现了几次，数从左到右越来越大。

先将离空隙（$4\sim 9$）最近的 $3$ 选 $1$ 个出来放到 $4$，再将小一点的 $3$ 个 $2$ 放到 $5\sim 7$，最后将最小的 $2$ 个 $1$ 放到 $8\sim 9$ 处。

一个数可能被放到多个不同的段中，如上图中的 $4$ 个 $2$，分别被放到了 $2$ 和 $5\sim 7$，代价分别是 $0$ 和 $3\sim 5$。

可以先把所有数被移到的段预处理出来，从最大的 $a$ 开始，开一个栈记录除了最后一段的所有空隙，每个数加入时，先把新的空隙加入栈，然后从栈顶开始，不停地把“过量”数移入空隙直到全部移完或空隙被用完，如果空隙被用完就往最后一段移。每次将若干个 $a$ 移到 $[l,r]$ 时，移到各个位置的代价分别是 $l-a,l+1-a,\dots,r-a$。

接下来，问题就转变为了：有 $k$ 个区间，每个区间内的每个数价格依次为 $l\sim r$，求花费不超过 $m$ 至多选多少个数。

贪心，从价格最小的开始选（证明：如果选的数中存在 $x$ 比没选的数 $y$ 大，把 $x$ 换成 $y$ 一定不会更差）。将区间离散化下来后差分求出每一段被多少个区间覆盖，如果能全选则全选然后考虑下一个，否则二分求出这段区间至多选多少个。

离散化至多将其划分为 $2k$ 个区间，可以证明 $k$ 不会超过 $2n$：每个空隙被用完是 $n$ 次，每组“过量”的数被移完是 $n$ 次，一共是 $2n$。

总复杂度：排序 $O(n\log n)$，预处理区间 $O(n)$，离散化 $O(n\log n)$，求答案 $O(n\log n)$，总复杂度 $O(n\log n)$。


# AC 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 200010;
int n;
ll m;
struct values{int a,b;}vls[N];
bool ord(values a,values b){
	return a.a<b.a;
}

struct reg{ll l,r;};
int k;
reg vc[N*2],stk[N];

void exchange(){
	k = 0;
	ll top = 0,stk_top = 0;
	
	vc[++k] = {0,vls[n].b-1};
	top = vls[n].a+vls[n].b;
	
	
	for(int i = n-1;i >= 1;i--){
		stk[++stk_top] = {vls[i].a,vls[i+1].a-1};
		
		int a = vls[i].a,b = vls[i].b;
		
		while(stk_top>0){
			ll l = stk[stk_top].l,r = stk[stk_top].r;
			stk_top--;
			
			if(b<=r-l+1){
				vc[++k] = {l-a,l+b-1-a};
				if(b<r-l+1) stk[++stk_top] = {l+b,r};
				b = 0;
				break;
			}
			else{
				vc[++k] = {l-a,r-a};
				b -= r-l+1;
			}
		}
		if(b){
			vc[++k] = {top-a,top-a+b-1};
			top += b;
		}
	}
}//转化问题，用栈把区间找出来

ll val[N*4];
int vcnt;

void discretization(){
	vcnt = 0;
	for(int i = 1;i <= k;i++){
		val[vcnt++] = vc[i].l-1;
		val[vcnt++] = vc[i].r;
	}
	sort(val,val+vcnt);
	vcnt = unique(val,val+vcnt)-val-1;
	for(int i = 1;i <= k;i++){
		vc[i].l = lower_bound(val,val+vcnt+1,vc[i].l-1)-val+1;
		vc[i].r = lower_bound(val,val+vcnt+1,vc[i].r)-val;
	}
}//离散化

int dif[N*4];

__int128 sum(ll l,ll r){
	return (__int128)(l+r)*(r-l+1)/2;
}

void add(int l,int r){dif[l]++,dif[r+1]--;}
void clear(){for(int i = 1;i <= vcnt+1;i++) dif[i] = 0;}//差分，区间加单点查

int main(){
	int t;
	cin>>t;
	while(t--){
		cin>>n>>m;
		for(int i = 1;i <= n;i++) cin>>vls[i].a>>vls[i].b;
		sort(vls+1,vls+n+1,ord);
		
		exchange();
		
		discretization();
		
		for(int i = 1;i <= k;i++) add(vc[i].l,vc[i].r);
		
		int cnt = 0;
		ll ans = 0;
		for(int i = 1;i <= vcnt;i++){
			cnt += dif[i];
			if(sum(val[i-1]+1,val[i])*cnt<=m){//整段都能取
				m -= sum(val[i-1]+1,val[i])*cnt;
				ans += (val[i]-val[i-1])*cnt;
			}
			else{//这段只能取一部分
				ll l = val[i-1],r = val[i]-1;
				while(l<=r){//二分找能取得最大值
					ll mid = l+((r-l)>>1);
					if(sum(val[i-1]+1,mid)*cnt<=(__int128)m) l = mid+1;
					else r = mid-1;
				}
				ans += (r-val[i-1])*cnt;
				m -= sum(val[i-1]+1,r)*cnt;
				r++;
				ans += m/r;//别忘了把不足 cnt 的加上
				break;
			}
		}//贪心
		
		cout<<ans<<'\n';
		
		clear();
	}
}
```

---

### 题解 2：题解：AT_abc486_f [ABC486F] Increasing Diversity

- 作者：_CuAgain_（UID 2217867）
- 发布时间：2026-12-07 15:12
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vdkwuz9e

## 题目大意

给你 $n$ 对整数 $(a_i,b_i)$，初始时，黑板上写有 $b_i$ 个 $a_i$。你可以进行至多 $m$ 次操作，每次选黑板上一个数并把它加一。问操作后黑板上最多能有几个不同的数。

## 分析

先考虑没有 $m$ 限制的情况，显然我们可以让所有的数都不一样。考虑如何构造这样的操作。一种可行的方法是：先把 $a$ 降序排序，按这个顺序，对于每个 $i$，把一个 $a_i$ 留下，剩下 $b_i-1$ 个加上去填上面的“坑”。

举个例子：如下输入（$m$ 足够大）

```
1
4 1000000000
1 3
3 2
6 3
8 4
```

那么可以构造出如下操作：

![](https://cdn.luogu.com.cn/upload/image_hosting/4w9w607r.webp)

所谓“坑”就是一些没有出现在黑板的区间，可以用栈维护。对于每个 $i$，如果和（降序的）前驱之间有空隙，就把空隙压入栈。然后不断地取栈顶，填上，直到所有的 $a_i$ 都被用完。

这里填的区间总数，也就是 $i$ 填的区间数的总和，是 $O(n)$ 的。简单分析一下，每个 $i$ 在填空的时候有两种情况，填满和填不满。每个 $i$ 最多填不满一次（用完了就不会继续），总共最多填满 $n-1$ 次，加起来就是 $O(n)$ 的。

接下来考虑 $m$ 的限制。由于每次把某个 $a$ 加成 $a'$ 的时候，都会消耗 $a'-a$ 次操作，产生一个新数，所以这个题目可以看成收益全为 $1$ 的背包，做法就是选最便宜的物品直到容量用完，实际上不需要背包。

我的实现是，记录下每个 $i$ 填的区间作为候选，二分 $x$ 表示完成所有代价不超过 $x$ 的操作，算出这种情况下花多少代价，得到多少收益，把剩下的预算拿来做代价 $x+1$ 的操作，即可。

此时上文的填坑方法方法的优势就出来了。如下图，如果我要用蓝色操作，那么绿色操作一定已经用了，因为他们的代价比蓝色操作小。这样就不用担心“悬空”的操作导致不优了。

![](https://cdn.luogu.com.cn/upload/image_hosting/bnhh66h4.webp)

![](https://cdn.luogu.com.cn/upload/image_hosting/zzq7nzem.webp)

还有一些细节，写在注释里了。

[ac 记录](https://atcoder.jp/contests/abc486/submissions/81344288)

```cpp
#include<bits/stdc++.h>
#define int __int128
using namespace std;
const int N=200005;
int T,n,m,ans;
int val;
struct str{
	int a,b;
}a[N];
vector<str> vec[N];  //每个点的候选操作
int in(){
	int res=0; char ch=getchar();
	while(ch<'0'||ch>'9') ch=getchar();
	while(ch>='0'&&ch<='9'){
		res=res*10+ch-'0'; ch=getchar();
	}
	return res;
}
void write(int x){
	if(x>9){
		write(x/10);
	}
	putchar(x%10+'0');
}
bool cmp(str x,str y){
	return x.a>y.a;
}
bool check(int x){  //进行所有价格小于x的操作
	val=0;
	int cost=0,cnt=0;  //cnt有多少价格x+1的操作
	str tmp;
	for(int i=1;i<=n;++i){
		for(int j=0;j<vec[i].size();++j){
			tmp=vec[i][j];
			if(tmp.a-a[i].a==x+1) cnt++;
			if(tmp.a-a[i].a>x) break;
			if(tmp.b-a[i].a<=x){
				cost+=(int)(tmp.a+tmp.b)*(tmp.b-tmp.a+1)/2-(int)(tmp.b-tmp.a+1)*a[i].a;  //我担心这里爆long long，因此开了int128
				val+=(tmp.b-tmp.a+1);
			}
			else{
				int pos=a[i].a+x;
				cost+=(int)(tmp.a+pos)*(pos-tmp.a+1)/2-(int)(pos-tmp.a+1)*a[i].a;
				val+=(pos-tmp.a+1);
				cnt++;
			}
			if(cost>(int)m) return 0;
		}
	}
	if(cost>m) return 0;
	val+=min((m-cost)/(x+1),cnt);  //剩下的机会，给价格为x+1的操作
	return 1;
}
void ini(){
	ans=0;
	for(int i=1;i<=n;++i) vec[i].clear();
}
void solve(){
	n=in(),m=in();
	for(int i=1;i<=n;++i) a[i].a=in(),a[i].b=in(),a[i].b--;  //b变成“剩多少可调动资源”
	sort(a+1,a+n+1,cmp);
	stack<str> stk;  //前面的空隙
	if(a[1].b) vec[1].push_back((str){a[1].a+1,a[1].a+a[1].b});
	stk.push((str){a[1].a+a[1].b+1,1000000000000000000});  //往大了填
	a[1].b=0;
	for(int i=2;i<=n;++i){
		if(a[i].a!=a[i-1].a-1) stk.push((str){a[i].a+1,a[i-1].a-1});
		str tmp;
		while(a[i].b){
			tmp=stk.top(); stk.pop();
			if(tmp.b-tmp.a+1<=a[i].b){  //能填满
				vec[i].push_back(tmp);
				a[i].b-=tmp.b-tmp.a+1;
			}
			else{  //填不满
				vec[i].push_back((str){tmp.a,tmp.a+a[i].b-1});
				stk.push((str){tmp.a+a[i].b,tmp.b});
				a[i].b=0;
			}
		}
	}
	int l=0,r=1e18,mid;
	while(l<r){
		mid=(l+r+1)>>1;
		if(check(mid)){
			l=mid;
			ans=max(ans,val);
		}
		else r=mid-1;
	}
	check(l); ans=max(ans,val);  //若最后l==0，ans是没有更新的。
	write(n+ans); putchar('\n');
	ini();
}
signed main(){
	T=in();
	while(T--){
		solve();
	}
	return 0;
}
```

---

