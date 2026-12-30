# AT_arc215_b [ARC215B] Stolen Necklace

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc215_b

## 题目描述

有 $2N$ 个宝石按从左到右排成一行，第 $i$ 个宝石的类型为 $A_i$。这里，$A_i$ 是一个 $1$ 到 $N$ 之间的整数，并且每种类型的宝石恰好有两个。

你需要插入若干分隔符，满足以下条件：

- 每个分隔符的位置由整数 $i$ 表示（$1 \leq i \leq 2N-1$），即分割在第 $i$ 个和第 $(i+1)$ 个宝石之间。
- 同一位置不能有两个或更多分隔符。
- 分隔符的数量 $K$ 不超过 $N$。
- 插入 $K$ 个分隔符后，宝石被分为 $K + 1$ 段。把所有奇数段（从左到右的第 1、3、5、……段）中的宝石取出来，恰好能得到每种类型 $1, 2, \ldots, N$ 的各一个宝石。

请输出一种满足条件的分隔符插入方式。可以证明一定存在这种分隔方式。

你将获得 $T$ 组测试数据。请解决每组数据。

## 输入格式

输入按下述格式从标准输入读入：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N$  $A_1$  $A_2$  $\ldots$  $A_{2N}$

## 输出格式

按顺序分别输出 $T$ 组测试数据的答案。

对于每组测试数据，输出一种满足条件的分隔符插入方式。具体来说，令 $K$ 为分隔符的数量，$C_1, C_2, \ldots, C_K$ 表示分隔符的位置（严格递增），输出如下格式：

> $K$  $C_1$  $C_2$  $\ldots$  $C_K$

这里 $K$ 必须不超过 $N$。

## 样例

### 样例输入 #1

```text
2
3
1 2 2 3 3 1
5
1 2 3 4 5 5 4 3 2 1
```

### 样例输出 #1

```text
3
1 2 4
1
5
```

## 提示

### 样例解释 1

对于第一组数据，把分隔符插在 $1, 2, 4$ 处，会把宝石分成如下各段 $(1),(2),(2,3),(3,1)$，收集所有奇数段的宝石后，恰好得到每种类型 $1,2,3$ 的各一个宝石。

### 约束条件

- $1 \leq T \leq 10^5$
- $1 \leq N \leq 2\times 10^5$
- $1 \leq A_i \leq N$（$1 \leq i \leq 2N$）
- 每种类型的宝石恰好有 2 个。即对于每个 $x$（$1 \leq x \leq N$），恰好存在两个下标 $i$ 满足 $A_i=x$。
- 所有测试数据的 $N$ 之和不超过 $2 \times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：Lucyna_Kushinada（UID 695194）
- 发布时间：2026-02-25 22:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zmh99r1i

转化题意到经典问题。

设数字 $i$ 第一次出现的位置为 $l_i$，最后一次为 $r_i$。

构造合法，当且仅当对于每个 $i$，都有 $l_i$ 所在段编号和 $r_i$ 所在段编号的奇偶性不同。

也就是 $l_i$ 和 $r_i$ 间要插奇数个板子。

则问题转化为，有长度为 $2n-1$ 的数轴给出 $n$ 个区间 $[l_i,r_i-1]$，在数轴上进行点覆盖，要求每个区间内都被奇数个点覆盖。

这是经典问题，按右端点排序后贪心（如果要放点就放到右端点）即可。

[赛时实现](https://atcoder.jp/contests/arc215/submissions/73536703)

---

### 题解 2：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-03-01 19:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ehg82uj3

场上试图推一些性质结果发现可以随便做，绷。按序遍历每个元素，如果该元素颜色第一次出现，不放隔板随着前面元素的奇偶性，第二次出现时如果前一元素所在块奇偶与上次出现相同，新添一个隔板即可。容易发现这么直接做最多只会加 $n$ 个隔板，于是就做完了。

---

### 题解 3：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：cdlight（UID 230989）
- 发布时间：2026-02-25 14:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xkxhvubh

前言：这是一个与官方题解思路不太一样的做法，感谢同学 jianami 帮忙指出一开始的错误喵～ 

## 主要思路：
一共只有两类， 所以标记奇数段为类型 1，偶数段标记为类型 0。 

经过一定观察可以发现，一开始把所有第一次出现的数标为 1，第二次出现的标为 0，就必然会形成一个 1 开头的 01 序列。把这个序列在 01 交替的地方切开，在不考虑划分次数的限制时，就是一个满足条件的划分。

但是这样一旦交替频繁就会次数超限，所以把划分次数限制纳入考虑。我们发现，一对值相同的数，是可以交换 01 类型的。所以考虑通过这种交换类型的“微调”操作，使得 01 交替段数尽量少。  

使用一个 check 函数来比较交换是否更优。这个函数要考虑的是对于一对位置，交换前后两个位置与前一个数构成的 01 不同的数量变多或变少（我的实际实现有略微区别） 

我之前错过的一个点：同时考虑了前驱和后继，但是忽略了后继后面还要进行修改，没有正确性，只考虑前驱就够了。

## 代码：
```cpp
#include<iostream>
#include<algorithm>
#include<cstdio>
#include<queue>
using namespace std;
typedef long long ll;
const int maxn=400020;
ll T,k,n,ans,a[maxn],vis[maxn],pos[maxn],g[maxn],L,sum;
int check(int x,int s){
	int cnt=0;
	if(g[x-1]!=s&&g[x-1]!=2){
		cnt++;
	}
	return cnt;
}
int main(){
	cin>>T;
	while(T--){
		cin>>n;for(int i=1;i<=2*n;i++){vis[i]=pos[i]=0;}
		g[0]=g[2*n+1]=2;
		for(int i=1;i<=2*n;i++){
			cin>>a[i];
			if(vis[a[i]]){
				pos[i]=vis[a[i]];
				pos[vis[a[i]]]=i;
				g[i]=0;
			}
			else{
				g[i]=1;vis[a[i]]=i;
			}
		}
		for(int i=1;i<=2*n;i++){
			int x=i,y=pos[i];
			if(check(x,g[x])+check(y,g[y])>check(x,g[y])+check(y,g[x])){
				swap(g[x],g[y]);
			}
		}
		//int xr=g[1]^0;
		int cnt=0;
		for(int i=2;i<=2*n;i++){
			if(g[i]!=g[i-1]){
				cnt++;
			}
		}
		cout<<cnt<<endl;
		for(int i=2;i<=2*n;i++){
			if(g[i]!=g[i-1]){
				cout<<i-1<<' ';
			}
		}
		cout<<endl;
	}
	return 0;
}

```
谢谢大家~

---

### 题解 4：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-05 10:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bi3eu8et

扫一遍数组 $a$，我们记 $b_{i,0/1}$ 为当前数 $i$ 有没有在奇数段或偶数段中出现过。设当前段为 $cur$，如果 $b_{a_i,cur} = 1$ 那么我们就需要在 $i - 1$ 放一个分隔符，然后令 $cur \leftarrow 1- cur$。反之 $b_{a_i,cur} \leftarrow 1$。这样的话我们放分隔符只可能在每个数第二次出现位置前面那个空放，因此分隔符数量 $\le N$。

数组 $a$ 大小记得开两倍。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 4e+5 + 5;
int T, n;
int a[maxn];
bool b[maxn][2];
vector<int> ans;
inline void GOGOGO() {
    cin >> n;
    n *= 2;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        b[i][0] = b[i][1] = 0;
    }
    int cur = 0;
    ans.clear();
    for (int i = 1; i <= n; i++) {
        // cout << "i: " << i << " a[i]: " << a[i] << " cur: " << cur << '\n';
        if (b[a[i]][cur]) {
            ans.push_back(i - 1);
            cur ^= 1;
        }
        b[a[i]][cur] = 1;
    }
    cout << ans.size() << '\n';
    for (int i : ans) cout << i << ' ';
    cout << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::

---

### 题解 5：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：Iruka_Okazaki（UID 507374）
- 发布时间：2026-02-26 17:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m0npcdg8

简单题。

可以直接贪心：

- 假设当前的数是第一次出现则直接不管。
- 如果是第二次，那么考虑会不会和前一个在同一个集合内，如果在则直接在这个数前面划分即可。

由于只有第二种操作会导致划分，所以划分数最多为 $n$，所以就对了。

[code](https://atcoder.jp/contests/arc215/submissions/73628406)。

---

### 题解 6：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-02-26 13:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8l61bi68

给一个和官解不一样且实现简单的做法。

因为考虑隔板位置较为困难，所以不如考虑每种数是第一个数作为答案还是第二个。对于 $A_1$，强制选第一个作为答案。然后从左往右扫。

1. 如果前一位的数作为答案。如果当前数还没有作为答案，那就作为答案，这样，两数之间不用插板。否则，没有办法，必须要插板。

2. 如果前一位的数不作为答案。同理，如果该数第一次出现或已经作为答案，则贪心地不作为答案。否则，强制作为答案。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=4e5+5;
int t;
int n;
int a[N];
bool cnt[N];//出现次数
bool p[N];//选没有
bool ans[N];
int main(){
	scanf("%d",&t);
	while(t--){
		scanf("%d",&n);
		for(int i=1;i<=2*n;i++){
			scanf("%d",a+i);
			cnt[i]=0;
			p[i]=0;
			ans[i]=0;
		}
		ans[1]=1;
		cnt[a[1]]=1;
		p[a[1]]=1;
		for(int i=2;i<=2*n;i++){
			if(!cnt[a[i]]){
				cnt[a[i]]=1;
				if(ans[i-1]){
					ans[i]=1;
					p[a[i]]=1;
				}
			}
			else if(!p[a[i]]){
				ans[i]=1;
				p[a[i]]=1;
			}
		}
		int sum=0;
//		for(int i=1;i<=2*n;i++){
//			cout<<ans[i]<<' ';
//		}
//		cout<<endl;
		for(int i=2;i<=2*n;i++){
			if(ans[i-1]^ans[i]){
				++sum;
			}
		}
		printf("%d\n",sum);
		for(int i=2;i<=2*n;i++){
			if(ans[i-1]^ans[i]){
				printf("%d ",i-1);
			}
		}
		ptc('\n');
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/arc215/submissions/73537421)。

---

### 题解 7：AT_arc215_b [ARC215B] Stolen Necklace 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-02-23 20:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h2vpbnm5

:::::info[题目基本信息]
考察：构造（$1216$）。  

题目简介：  
$t$ 组数据，每组数据给定一个长度为 $2n$ 的序列 $\{a_{2n}\}$，其中 $1$ 到 $n$ 的每一个整数都恰好出现了两次，然后你需要将这个序列划分为至多 $n+1$ 个非空的部分，满足从左到右的第奇数个部分中 $1$ 到 $n$ 各恰好出现了 $1$ 次。  

数据范围：  
- $1\le t\le 10^5$
- $1\le n,\sum n\le 2\times 10^5$

时空限制：
- 时间限制：2s。
- 空间限制：1GB。
:::::
由题目易得第偶数个部分中 $1$ 到 $n$ 也各出现了 $1$ 次，也就是说 $1$ 到 $n$ 中的每两个数，一个在第奇数个部分，一个在第偶数个部分，也就是说我们填了一个数另外一个数的部分的奇偶性也就固定了。  

考虑每种数的第一个乱填然后第二个补救，那我们考虑第一个数就按照前面那个数来填，这样只有每种数的第二个数可能会额外贡献一个部分，那么最终的部分数量就在 $n+1$ 以内了。  

时空复杂度均为 $\Theta(n)$。  

[code](https://atcoder.jp/contests/arc215/submissions/73547181)

---

### 题解 8：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-05-30 18:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sdo4ltqi

题目要求是两个相同宝石在不同奇偶块，那么它们之间的分隔符要求奇数个。\
得到对分割点的若干限制区间，然后按右端点排序贪心地选点即可，这个很典。\
时间复杂度主要是排序和树状数组，$O(n\log n)$。
:::info[code]
```cpp
#include<bits/stdc++.h>
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
#define inv(x) qpow(x,mod-2)
#define pb emplace_back
#define mp make_pair
#define fir first
#define sec second
#define ptc putchar
#define pii pair<int,int>
#define i128 __int128
//#define int long long
//#define gc() (_b1==_b2&&(_b2=(_b1=buf)+fread(buf,1,1<<21,stdin),_b1==_b2)?EOF:*_b1++)
#define gc() getchar()
using namespace std;
typedef long long ll;
typedef double db;
typedef long double ldb;
int rd();int qpow(int x,int y);
template<class T1,class T2>void chkmax(T1&a,const T2&b){if(a<b)a=b;}
template<class T1,class T2>void chkmin(T1&a,const T2&b){if(b<a)a=b;}
template<typename...T>void rd(T&...t);
char buf[1<<21],*_b1=buf,*_b2=buf;
const int N=2e5+1,mod=998244353,inf=1e9;
int T,n,a[N*2];
pii q[N];
int cnt;
bool cmp(pii x,pii y){
	if(x.sec==y.sec)return x.fir<y.fir;
	return x.sec<y.sec;
}
int t[N*2];
void add(int x,int y){
	while(x<=n*2){
		t[x]+=y,x+=(x&-x);
	}
}
int find(int x){
	int res=0;
	while(x){
		res+=t[x],x-=(x&-x);
	}
	return res;
}
void sol(){
	rd(n);
	F(i,1,n*2){
		rd(a[i]);
		if(q[a[i]].fir)q[a[i]].sec=i-1;
		else q[a[i]].fir=i;
	}
	sort(q+1,q+1+n,cmp);
	F(i,1,n){
		if((find(q[i].sec)-find(q[i].fir-1))%2==0){
			add(q[i].sec,1);
		}
	}
	vector<int>ans;
	F(i,1,n*2-1){
		if(find(i)-find(i-1)){
			ans.pb(i);
		}
	}
	printf("%d\n",(int)ans.size());
	F(i,0,(int)ans.size()-1)printf("%d ",ans[i]);
	printf("\n");
	F(i,1,2*n)t[i]=0;
	F(i,1,n)q[i]=mp(0,0);
}
signed main(){
	rd(T);
	while(T--)sol();
}
int rd(){
    int x=0,f=1,ch=gc();
    while(ch!=EOF&&!isdigit(ch))f=ch=='-'?-1:f,ch=gc();
    if(ch==EOF)return 0;
    while(isdigit(ch))x=x*10+ch-'0',ch=gc();
    return x*f;
}
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=(1ll*res*x)%mod;
		x=(1ll*x*x)%mod,y>>=1;
	}
	return res;
}
template<typename...T>void rd(T&...t){
	int _rd[]={(t=rd(),0)...};(void)_rd;
}
/*
int h[N],e[N*2],to[N*2],idx;
void add(int x,int y){
	e[++idx]=y,to[idx]=h[x],h[x]=idx;
}
*/
```
:::

---

### 题解 9：ARC_215_B题解

- 作者：Augustus_Deception（UID 1408853）
- 发布时间：2026-02-25 21:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a8tzrtna

这题的核心其实就一句话：**同一种颜色的两个珠子必须被奇数条分隔线隔开**。

#### 为什么？

因为只有这样，一个才会落在奇数段（$1, 3, 5, \ldots$），另一个落在偶数段，奇数段才能恰好收集到一个。

如果隔了偶数条（包括 $0$ 条），两个要么都在奇数段，要么都在偶数段，结果就多了一个或少了一个，不符合要求。

#### 那如何构造呢？

本质上，我们要构造一组位置，使得每对相同颜色的左右位置之间，分隔线数量是奇数，而且总分隔线 $\le N$。

一个很自然的贪心思路是从左到右处理：

- 维护当前所在的“段的奇偶性”（初始是奇数段）
- 第一次遇到某种颜色，就记住它当前属于奇数段还是偶数段
- 第二次遇到同一种颜色时：
  - 如果它现在也属于跟第一次一样的奇偶段 → 坏了，两个都会被收集
  - 那就在“当前珠子前面”补一条分隔线，把当前段翻转成相反的奇偶性
  - 这样第二次的就跑到另一类段去了

每次补分隔线只发生在“第二次出现且奇偶冲突”时，每种颜色最多补一次，所以总共最多 $N$ 条，不会超。

这个过程保证了所有颜色最终都一奇一偶，也就满足了条件。

就这样，思路本身其实挺直白的，就是这个“奇数次翻转”的约束 + 贪心维护当前奇偶的做法。

### AC code

其实还是挺简洁的，写起来也比较清新。

[**AC code**](https://atcoder.jp/contests/arc215/submissions/73536196)

---

### 题解 10：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-02-28 02:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uskait99

好想好写。

一个分段处为一个标记，不难发现题意等价于任意一对同色点之间的所有分段中恰有奇数个标记。此时一定恰好二者在奇偶性不同的段中。

注意到可以线性扫描序列，到每对点靠右的那个时候，看一下这个点与其对应点之间是不是恰有奇数个，如果不是在当前加一个标记即可。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define MAXN 400005

int n,a[MAXN],D[MAXN],L[MAXN],R[MAXN];
int atr[MAXN],s[MAXN];

//等价于每个区间内有奇数个 1，区间端点自由，直接裸构造即可

inline void solve(){
	scanf("%lld",&n);
	for( int i = 1 ; i <= 2 * n ; i ++ ) scanf("%lld",&a[i]);
	for( int i = 1 ; i <= 2 * n ; i ++ ) R[a[i]] = i;
	for( int i = 2 * n ; i >= 1 ; i -- ) L[a[i]] = i;
	for( int i = 1 ; i <= n ; i ++ ) R[i] --,atr[R[i]] = i;
	vector<int> Ans; int now = 0;
	for( int i = 1 ; i < 2 * n ; i ++ ){
		int p = atr[i]; if( !p ){ s[i] = s[i - 1]; continue; }
		int l = L[p];
		if( !( now ^ s[l - 1] ) ){
			Ans.emplace_back( i ),now ^= 1,s[i] = s[i - 1] ^ 1;
		}
		else s[i] = s[i - 1];
	}
	// cerr << s[3] << "\n";
	printf("%lld\n",(int)Ans.size());
	for( int ele : Ans ) printf("%lld ",ele);
	puts("");
	for( int i = 1 ; i <= 2 * n ; i ++ ) L[i] = R[i] = a[i] = s[i] = atr[i] = 0; 
}

signed main(){
	int t; scanf("%lld",&t);
	while( t -- ) solve();
	return 0;
}
```

---

### 题解 11：题解：AT_arc215_b [ARC215B] Stolen Necklace

- 作者：Ethan812820（UID 1112010）
- 发布时间：2026-02-25 14:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l45c98z0

设某一个数在序列中的位置为 $x$ 和 $y$，则 $x$ 和 $y$ 之间一定有奇数个隔板。  
我们可以按如下方式构造：
1. 把所有数对应的 $x$ 和 $y$ 组成的数对按 $y$ 从小到大排序；
2. 从 $1$ 到 $n$ 遍历每个数对，如果该数对的 $x$ 和 $y$ 之间已经放了偶数个隔板，则在紧贴着 $y$ 之前的位置（$y-1$ 之后）放一个隔板。由于所有 $x$ 和 $y$ 均不重复，故不会影响到前面的数对。  

不难发现隔板数最多为 $n$ 个。  
[代码](https://atcoder.jp/contests/arc215/submissions/73540663)

---

