# AT_abc215_e [ABC215E] Chain Contestant

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc215_e

## 题目描述

在另一个世界的 AtCoder 中，目前正在举办 AAC, ..., AJC 共 $10$ 种类型的比赛，接下来还将举办 $N$ 场比赛。  
每场比赛的类型以字符串 $S$ 给出，$S$ 的第 $i$ 个字符为 $x$ 时，表示第 $i$ 场比赛为 A$x$C。  
鹿 AtCoDeer 君将从 $N$ 场比赛中选择至少一场参加，并且选择的比赛需要满足以下条件：

- 选中的比赛按原顺序抽取后，各种类型的比赛必须是连续的一段。
  - 更严格地说，假设 AtCoDeer 君参加了 $x$ 场比赛，且第 $i$ 场比赛的类型为 $T_i$，那么对于所有满足 $1 \le i < j < k \le x$ 的整数三元组 $(i, j, k)$，如果 $T_i = T_k$，则必须有 $T_i = T_j$。

请你求出 AtCoDeer 君可以选择参赛的方案数对 $998244353$ 取模的结果。  
注意，如果存在某场比赛 $c$，在一种选择中参加了而在另一种选择中没有，则这两种选择视为不同。

## 输入格式

输入以以下格式从标准输入读入。

> $N\\S$

## 输出格式

请输出一个整数作为答案。

## 样例

### 样例输入 #1

```text
4
BGBH
```

### 样例输出 #1

```text
13
```

### 样例输入 #2

```text
100
BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBIEIJEIJIJCGCCFGIEBIHFCGFBFAEJIEJAJJHHEBBBJJJGJJJCCCBAAADCEHIIFEHHBGF
```

### 样例输出 #2

```text
330219020
```

## 提示

#### 限制

- $1 \le N \le 1000$
- $|S| = N$
- $S$ 只包含大写英文字母 `A` 到 `J`

#### 样例解释 1

例如，选择第 $1,3$ 场比赛，或选择第 $2,4$ 场比赛，都是满足条件的方案。  
而选择第 $1,2,3,4$ 场比赛时，ABC 类型的比赛没有连成一段，对于三元组 $(i, j, k) = (1, 2, 3)$ 不满足条件。  
另外，全部不参加比赛也是不允许的。  
满足题意的参赛方案共有 $13$ 种。

#### 样例解释 2

注意，答案需要对 $998244353$ 取模。

---

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC215E 题解

- 作者：Yealin（UID 706523）
- 发布时间：2023-10-08 19:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ogk3084d

## Solution 

考场 `(s&w)==w` 写成了 `s&w==w` 调了 1h，警钟敲烂。

先转化一下题目条件：对于一个满足条件的子集，相同的元素一定连续出现。

然后不难想到定义 $f_{i,j}$ 表示前 $i$ 个元素，以字符 $j$ 结尾的方案数，但是没法转移，所以重新定义 $f_{i,s,j}$ 表示前 $i$ 个元素，取过的元素集合为 $s$，以字符 $j$ 结尾的方案数。

转移无非两种情况：

1. $a_i$ 这种字符在前面出现过，$f_{i,j,a_i}=f_{i-1,j,a_i}$。

2. $a_i$ 这种字符在前面并未出现过，$f_{i,j,a_i}=\sum\limits_{p=1}^{10}\sum\limits_{k=1}^{i-1}f_{k,j,p}$。

发现其中的 $\sum\limits_{k=1}^{i-1}f_{k,j,p}$ 可以用前缀和优化，于是总的时间复杂度为 $O(nm2^m)$，其中 $m$ 为 $10$，即为 `A` 到 `J` 的字符数。

```cpp
#include<bits/stdc++.h>
#define int long long
#define x first
#define y second 
#define il inline 
#define db double
#define il inline 
#define low(x) x&-x 
#define pb(x) push_back(x) 
#define debug() puts("-------")  
using namespace std;
typedef pair<int,int> pii;
typedef pair<int,pii> PII; 
const int N=1010,M=1<<11,K=11,Mod=998244353;  
int n; 
char a[N]; 
int f[N][M][K],g[N][K];   
struct Mind{ 
	il bool operator<(Mind &Cyan)const{ } 
}; 
il int read(){ 
	int x=0,f=1; char c=getchar();
	while(c<'0'||c>'9'){ if(c=='-') f=-1; c=getchar(); }
	while(c>='0'&&c<='9'){ x=(x<<3)+(x<<1)+c-48; c=getchar(); } 
	return x*f;
} 
signed main(){ 
//	freopen("chain.in","r",stdin); 
//	freopen("chain.out","w",stdout); 
	n=read(); int ans=0; 
	for(int i=1,x;i<=n;i++) cin>>a[i],x=a[i]-'A',f[i][1<<x][x]=1;  
	int p=a[1]-'A'; g[1<<p][p]=1; 
	for(int i=2;i<=n;i++){ 
		int x=a[i]-'A',w=1<<x; 
		for(int s=0;s<M;s++){ 
			if((s&w)==w){ 
				f[i][s][x]=(f[i][s][x]+g[s][x])%Mod; 
				continue; 
			} int sx=s|w;  
			for(int j=0;j<K;j++) if(j!=x) f[i][sx][x]=(f[i][sx][x]+g[s][j])%Mod; 
		} for(int s=0;s<M;s++) for(int j=0;j<K;j++) g[s][j]=(g[s][j]+f[i][s][j])%Mod; 	
	} for(int i=1;i<=n;i++){ 
		for(int s=0;s<M;s++){ 
			for(int j=0;j<K;j++){ 
				ans=(ans+f[i][s][j])%Mod; 
			} 
		} 
	} printf("%lld\n",ans); 
	return 0;
} /*

*/ 
```

---

### 题解 2：题解：AT_abc215_e [ABC215E] Chain Contestant

- 作者：zhangqixuan0819（UID 1250982）
- 发布时间：2026-06-25 13:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/56hmphb6

## 题意

从字符串 $s$ 中找到满足所有相同字母都在同一段的子序列的数量。

## 思路

观察到 $s$ 中只有 $10$ 种字母，长度只有 $1000$。
给 A 到 J 的字母编号 $0$ 到 $9$，自然地想到状压。设 $dp_{i,j,k}$ 表示前 $i$ 个字符，已经出现过的字符集合用二进制状态 $j$ 表示，最后一个选取的字符是 $k$。

其中 $j$ 从 $0000000000_B$ 到 $1111111111_B$，全没有到全有，$10$ 维压成 $1$ 维，即 $0$ 到 $1023$。
设 $S$ 转换成其编号所得的数组为 $num$。

转移可以刷表或填表。

#### 刷表

考虑在知道 $dp_{i,j,k}$ 的情况下如何推得下一位（第 $i+1$ 位，对应字符 $x$ 是 $num_{i+1}$）的某些答案。

在所有操作之前，先思考本位开头的情况：


$$dp_{i, 2^{num_i}, num_i} \leftarrow dp_{i, 2^{num_i}, num_i} + 1$$

首先是下一位不选，则状态直接继承：


$$dp_{i+1, j, k} \leftarrow dp_{i+1, j, k} + dp_{i, j, k}$$

其次是下一位选，分两种情况：

1. 若当前末尾字符 $k$ 与下一位字符 $x$ 相等（即 $x = k$），说明该字符连续出现：

$$dp_{i+1, j, k} \leftarrow dp_{i+1, j, k} + dp_{i, j, k}$$


2. 否则（即 $x \neq k$），若状态 $j$ 中第 $x$ 位未被标记为出现过（即 $(j \ \cap \ (2^ x)) = 0$），则可以作为新的一段接在后面：

$$dp_{i+1, j \cup (2^x), x} \leftarrow dp_{i+1, j \cup 2^x, x} + dp_{i, j, k}$$



Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1003, MOD = 998244353;
int n;
string s;

int num[N], dp[N][1024][10];
signed main() {
	cin >> n >> s;
	int n2 = 1 << 10;
	for(int i = 0; i < n; i++) {
		num[i+1]=s[i]-'A';
	}
	for(int i = 1; i <= n; i++) {
		// 按当前 num[i]
		int x = num[i+1],y=num[i];
		//num[i]做头
		dp[i][1<<y][y]++;
		 
		for(int j = 0; j < n2;++j) {
			for(int k = 0; k < 10; k++) {
				// 不选 x 
				dp[i+1][j][k] += dp[i][j][k];
				dp[i+1][j][k]%=MOD;
				// 选 x
				if(x == k) {
					dp[i+1][j][k] += dp[i][j][k];
					dp[i+1][j][k]%=MOD;
				}
				else if(!(j&(1<<x))) {
					dp[i+1][j|(1<<x)][x] += dp[i][j][k];
					dp[i+1][j|(1<<x)][x]%=MOD;
				} 
			}
			
		} 
	}
	int ans = 0;
	for(int j = 1; j < n2; j++) {
		for(int k = 0; k < 10; k++) {
			ans += dp[n][j][k];
			ans %= MOD;
		}
	}
	cout << ans << endl;
	return 0;
}

```

#### 填表

考虑如何用之前的情况推得当前第 $i$ 位的状态 $dp_{i,j,k}$（当前处理的字符 $x$ 是 $num_i$）。

首先，不选本位，继承上一位的状态：


$$dp_{i, j, k} \leftarrow dp_{i, j, k} + dp_{i-1, j, k}$$

其次，本位作为独立的新段开头：


$$dp_{i,2^x, x} \leftarrow  dp_{i,2^x, x} + 1$$

然后，考虑将当前字符 $x$ 接在上一位的状态后面进行转移：

1. 若 $x = k$，说明当前字符与上一位序列的末尾字符相同，延续原有的段：

$$dp_{i, j, x} \leftarrow dp_{i, j, x} + dp_{i-1, j, k}$$


2. 若 $x \neq k$，且状态 $j$ 的第 $x$ 位未被标记（即 $(j \ \cap \ (2^ x)) = 0$），则可以新开一段：

$$dp_{i, j \cup (2^x), x} \leftarrow dp_{i, j \cup (2^x), x} + dp_{i-1, j, k}$$



具体看代码。

Code

```cpp

#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1003, MOD = 998244353;
int n;
string s;
int num[N];
int dp[N][1024][10];
signed main() {
	cin >> n >> s;
	int n2 = 1 << 10;
	for(int i = 0; i < n; i++) {
		num[i+1]=s[i]-'A';
	}
	for(int i = 1; i <= n; i++) {
		int x = num[i];
		for(int j = 0; j < n2;++j) {
			for(int k = 0; k < 10; k++) {
				dp[i][j][k] += dp[i-1][j][k];
			}
		} 
		dp[i][1<<x][x]++;
		dp[i][1<<x][x]%=MOD;
		for(int j = 0; j < n2; j++) {
			for(int k = 0; k < 10; k++) {
				if(x == k) {
					dp[i][j][x] += dp[i-1][j][k];
					dp[i][j][k] %= MOD;
				} else {
					if(!(j&(1<<x))) {
						int nj = (j | 1 << x) ;
						dp[i][nj][x]+=dp[i-1][j][k];
						dp[i][nj][x]%=MOD; 
					}
				}
			}
		}
	}
	int ans = 0;
	for(int j = 1; j < n2; j++) {
		for(int k = 0; k < 10; ++k) {
			ans += dp[n][j][k];
			ans %=MOD;
		}
	}
	cout << ans << endl;
	return 0;
}

```

---

### 题解 3：ABC215E 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-06-03 19:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hoeilem4

## 前言

[题目传送门！](https://www.luogu.com.cn/problem/AT_abc215_e)

[更好的阅读体验？](https://www.cnblogs.com/liangbowen/p/17454445.html)

萌萌 DP 题。

## 思路

题目就是在说从 $a$ 里面按顺序掏出来一些字母，使得相同的字母都是相邻的（比如 `AABBBBCD` 可行，`AAABBCAA` 不行）。

看起来很不可做，突破口在于 $\text{A} \sim \text{J}$ 一共只有 $10$ 个字母，考虑**状压**。

---

设 $dp_{i,s}$ 表示选第 $i$ 个字母，当前选取的子集为 $s$（二进制状压），方案数。

直接刷表。对于子集 $s$ 中的一个已选位 $i$，枚举 $i < j \le n$：

+ 如果 $a_i = a_j$，说明可以将 $s$ 扩充上 $a_j$，所以 $dp_{j,s} \gets dp_{i,s}$。
+ 如果 $a_j \ne a_j$，分两种情况：
  + $a_j$ 已经在 $s$ 里出现过。由于 $a_i \ne a_j$，所以 $a_j$ 与它之前的伙伴并不相邻，不合法。
  + $a_j$ 并没有出现过。于是可以新开一个伙伴的组合，即 $dp_{j, s \cap a_i} \gets dp_{i, s}$。

初始化 $dp_{i, \{a_i\}} = 1$，答案即 $\sum\limits_{} dp_{i, s}$。

## 代码

时间复杂度 $O(n^2 2^T)$，$T$ 是 $a$ 出现的不同字母数。注意到代码里的两层枚举都有剪枝，所以实际跑起来飞快。

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int mod = 998244353;
int dp[1005][(1 << 10) + 5]; //dp[i][j] : 当前选第 i 个字母，选取子集为 j，方案数
int main()
{
	int n; string a;
	cin >> n >> a;
	for (char &x : a) x -= 'a';
	a = '%' + a;
	
	for (int i = 1; i <= n; i++) dp[i][1 << a[i]] = 1;
	for (int s = 0; s < (1 << 10); s++)
		for (int i = 1; i <= n; i++)
			if (s & (1 << a[i]))
				for (int j = i + 1; j <= n; j++) {
					if (a[i] == a[j])             (dp[j][s] += dp[i][s]) %= mod;
					else if (!(s & (1 << a[j])))  (dp[j][s | (1 << a[j])] += dp[i][s]) %= mod;
				}
	int ans = 0;
	for (int s = 0; s < (1 << 10); s++)
		for (int i = 1; i <= n; i++)
			ans = (ans + dp[i][s]) % mod;
	cout << ans;
}
```

希望能帮助到大家！

---

### 题解 4：题解：AT_abc215_e [ABC215E] Chain Contestant

- 作者：htjiajia（UID 1776248）
- 发布时间：2026-12-03 21:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oh4bk1db

状压 DP 水题。

用 $10$ 位二进制数 $i$ 表示已选类型集合，$dp_{i,c}$ 记录以类型 $c$ 结尾、集合为 $i$ 的方案数，$sum_i$ 为该集合总方案数。

若 $i$ 已含当前类型 $c$，只能续接 $dp_{i,c}$。否则可从所有不含 $c$ 的 $sum_i$ 转移，将 $c$ 加入集合。

最终答案为 $\sum_{i=1}^{n} sum_i$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod=998244353;
int n,dp[1050][10],sum[1050],he[1050],ans;
string s;
int main(){
    cin>>n>>s;
    sum[0]=1;
    for(char ch:s){
        int c=ch-'A';
        memset(he,0,sizeof(he));
        for(int i=0;i<1024;i++){
            if(i&(1<<c)){
                he[i]=(he[i]+dp[i][c])%mod;
            }else{
                int t=i|(1<<c);
                he[t]=(he[t]+sum[i])%mod;
            }
        }
        for(int i=0;i<1024;i++){
            dp[i][c]=(dp[i][c]+he[i])%mod;
            sum[i]=(sum[i]+he[i])%mod;
        }
    }
    for(int i=1;i<1024;i++){
        ans=(ans+sum[i])%mod;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 5：题解：AT_abc215_e [ABC215E] Chain Contestant

- 作者：Gilbert1206（UID 1274525）
- 发布时间：2026-02-04 09:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/itr4v40v

## 题解：AT_abc215_e [ABC215E] Chain Contestant

[题目传送门](https://www.luogu.com.cn/problem/AT_abc215_e)

[AC记录](https://atcoder.jp/contests/abc215/submissions/72982462)

## 思路

明显的状压 DP 题，考试时想了两个小时都没做出来。

很容易发现颜色数量最多只有 $10$ 个，但 $n\le 1000$。于是我们可以定义一个 $dp_{i,j}$ 表示最后一场比赛为第 $i$ 种类型，已经参加的比赛类型子集为 $j$。由于参加的比赛类型只有选或者不选，所以使用二进制代表子集即可。很容易想到 DP 的转移公式为：
$$dp_{i,j \cup i}= dp_{i,j \cup i}+dp_{k,j}$$

当然它也有限制，当 $i=k$ 时即代表还在同一个比赛类型或者 $x \cap y=\phi$ 时即代表为新的一个比赛类型且之前没有出现过才可以转移上述公式，其他的都是不符合连续比赛类型的转移。由于你需要按照顺序，所以你只需要从左往右遍历一遍 $0 \sim n-1$ 即可。

答案为 $\sum_{i = 0}^{9}\sum_{j = 0}^{2^{10}} dp_{i,j}$。初始化时 $dp_{0,0}=1$，但在输出时把答案减去 $1$，因为所有都不做时是不能计入答案。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1025,mod=998244353;
int a[N],dp[10][N],ans;
signed main(){
//	freopen("Chain.in","r",stdin);
//	freopen("Chain.out","w",stdout);
	int n;
	cin>>n;
	for(int i=0;i<n;i++){
		char x;
		cin>>x;
		a[i]=x-'A';
	}
	dp[0][0]=1;
	for(int i=0;i<n;i++){
		for(int k=(1<<10)-1;k>=0;k--){//这里必须为倒序，不然这就会多加。
			for(int j=0;j<=9;j++){
				if(a[i]==j||((1<<a[i])&k)==0){//两个条件判断
					dp[a[i]][k|(1<<a[i])]+=dp[j][k];
					dp[a[i]][k|(1<<a[i])]%=mod;
				}
			}
		}
	}
	for(int i=0;i<=9;i++){
		for(int j=0;j<(1<<10);j++){
			ans+=dp[i][j];
			ans%=mod;//边加边取模
		}
	}
	cout<<ans-1;
	return 0;
} 
```

---

### 题解 6：题解：AT_abc215_e [ABC215E] Chain Contestant

- 作者：CuFeO4（UID 752441）
- 发布时间：2025-01-14 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l34byccm

发现字符串中只有 $10$ 个字母，考虑状压。

设 $f_{i,S}$ 表示**强制选择**第 $i$ 个字符中，已经选择的子集为 $S$ 的方案数。

考虑转移，加入当前选择的为 $i$，考虑向 $j$ 转移。

1. 如果 $a_i=a_j$，那么有 $f_{j,S} \leftarrow f_{i,S}$。
2. 如果 $a_i\ne a_j$，那么当且仅当 $a_j$ 不在 $S$ 中时，$f_{j,S\cup a_j}\leftarrow f_{i,s}$。

依照上文模拟即可。

[code](https://atcoder.jp/contests/abc215/submissions/61680880)。

---

### 题解 7：题解：AT_abc215_e [ABC215E] Chain Contestant

- 作者：Meickol（UID 729895）
- 发布时间：2024-10-27 22:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u5b335j5

挺好的一道状压 DP 题，差点没能单出。

关键是要注意到题目中给定字符串的字符只有 $10$ 种，这也是我们解决本题的前提。

设 $\large f_{i,j,k}$ 表示前 $i$ 个数中已选择的数的集合为 $j$ 且最后一个位置选择的数为 $k$ 的方案总数。

设当前第 $i$ 个数为 $x$，我们转移基于选择第 $i$ 个数与不选第 $i$ 个数进行转移。

**情况一：选择第 $i$ 个数。为保证转移合法，存在两种情况：**

- 在前面的数中没有选择过 $x$ 这个数。
- 在前面的数中选择了 $x$，当且仅当前面选择了 $x$ 的位置只有 $i-1$ 这个位置。

**情况二：不选择第 $i$ 个数。**

- 那么前面的数可以任选。



思路就讲完了，代码实现时注意一些细节即可，就不多赘述了。

**参考代码**

```cpp
#define rep(x,y,z) for(int x=y;x<=z;x++)
typedef long long LL;
const int N=1e3+5,MOD=998244353;
int n;
LL f[N][1<<10][10];
void solve(){
	cin>>n;
	string s;
	cin>>s;
	s=" "+s;
	int maxj=(1<<10)-1;
	rep(i,1,n){
		int x=s[i]-'A';
		rep(j,0,maxj){
			rep(k,0,9) f[i][j][k]+=f[i-1][j][k],f[i][j][k]%=MOD;
			if(!((j>>x)&1)) continue;
			f[i][j][x]+=f[i-1][j][x],f[i][j][x]%=MOD;
			rep(k,0,9) if(k!=x) f[i][j][x]+=f[i-1][j-(1<<x)][k],f[i][j][x]%=MOD;
		}
		f[i][1<<x][x]++;
	}
	LL ans=0;
	rep(j,0,maxj){
		rep(k,0,9){
			ans+=f[n][j][k];
			ans%=MOD;
		}
	}
	cout<<ans;
}
```

---

### 题解 8：AT_abc215_e

- 作者：XuYueming（UID 728079）
- 发布时间：2024-08-24 20:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a8w0gt4y

## 前言

题目链接：[洛谷](https://www.luogu.com.cn/problem/AT_abc215_e)；[AtCoder](https://atcoder.jp/contests/abc215/tasks/abc215_e)。

最慢的点才跑 $2$ ms 的题解确定不看一看？

[更 good 的 reading experience](https://www.cnblogs.com/XuYueming/p/18374856)。

## 题意简述

给定长度为 $n$ 的字符串 $s$，其中 $s_i \in \Omega$，求有多少子序列 $T$ 满足任意 $x \in \Omega$，其在 $T$ 出现的位置为连续一段，当然，对 $998244353$ 取模。

$n \leq 10^5$，$|\Omega| \leq 14$，时间 $1$ 秒，空间 $5$ MB。

（嗯……其实原题 $n \leq 10^3$，$|\Omega| \leq 10$，时间 $2$ 秒，空间 $1$ GB。）

## 题目分析

一眼状压 DP。因为我们需要知道之前选过的字符集合，以及当前上一位选出来的字符是什么。所以我们考虑记 $f_{i, \mathcal{S}}$ 表示考虑前 $i$ 位，必选 $i$，选出的字符集合为 $\mathcal{S}$ 的方案数。注意区分集合 $\mathcal{S}$ 和字符串 $s$。有如下两种转移：

1. 当前字符是子序列第一位：
    直接 $f_{i, \lbrace s_i \rbrace} = 1$。
1. 当前字符不是子序列第一位：
    那么肯定是从 $j \in [1, i - 1]$ 拼接来的。枚举 $j$ 处选出的字符集合 $\mathcal{S}$，根据上一次选出的最后一位 $s_j$，结合题目要求有如下转移：

    $$
    f_{i, \mathcal{S} \cup \lbrace s_i \rbrace} \gets f_{i, \mathcal{S} \cup \lbrace s_i \rbrace} + \begin{cases}
    f_{j, \mathcal{S}}  & \text{ if } s_i = s_j \\
    f_{j, \mathcal{S}}  & \text{ if } s_i \neq s_j \land s_i \not \in \mathcal{S}  \\
    0  & \text{ otherwise }
    \end{cases}
    $$

    解释一下吧，第一种情况是直接接在 $j$ 之后，第二种情况是新开一段。

答案就是 $\sum \limits _ {i = 1} ^ n \sum \limits _ {\mathcal{S} \subseteq \Omega} f_{i, \mathcal{S}}$。

这样，时间复杂度是 $\Theta(n ^ 2 2 ^ {|\Omega|})$，~~菜爆了~~，无论时空都不优秀。优化思路是先把 $\Theta(n)$ 地枚举 $j$ 优化掉。自然想到可以滚一滚，删除 $i$ 这一维，但是这样我们不好判断上一次选出来的字符是什么，所以再加上一维 $k$ 表示上一次选出来的是哪一种字符。

类似 01 背包，我们每次需要让 $\mathcal{S}$ 从 $\Omega \rightarrow \varnothing$，即代码实现上的从大到小枚举。类似得到转移方程。对于每一个包含 $s_i$ 的 $\mathcal{S}$，计算 $f_{\mathcal{S}, s_i}$。

1. $f_{\mathcal{S}, s_i} \gets f_{\mathcal{S}, s_i} + f_{\mathcal{S}, s_i}$：
    表示选出 $s_i$，有 $f_{\mathcal{S}, s_i}$ 种方案，又由于 $f$ 被滚了，是类似前缀和的操作，所以累加上去。
1. $f_{\mathcal{S}, s_i} \gets f_{\mathcal{S}, s_i} + f_{\mathcal{S} \setminus \lbrace s_i \rbrace, k}$：
    表示新开一段，其中 $k \in \mathcal{S} \setminus \lbrace s_i \rbrace$。

注意到，我们还有把当前字符选出来成为第一位这一操作，由于滚动数组，我们不能再上述操作前修改，而是再上述操作后使 $f_{\lbrace s_i \rbrace, s_i} \gets f_{\lbrace s_i \rbrace, s_i} + 1$。

统计答案显然是 $\sum \limits _ {\mathcal{S} \subseteq \Omega} \sum \limits _ {i \in \mathcal{S}} f_{\mathcal{S}, i}$。

时间复杂度优化到 $\Theta(n |\Omega| 2^{|\Omega}|)$，还是不够。

发现瓶颈在枚举 $k$ 的过程中。我们发现对于 $k \not \in \mathcal{S} \setminus \lbrace s_i \rbrace$ 的情况，由于 $f_{\mathcal{S} \setminus \lbrace s_i \rbrace, k} = 0$，并不会对答案产生影响。所以等价于求 $\sum \limits _ {k \in \Omega} f_{\mathcal{S} \setminus \lbrace s_i \rbrace, k}$。所以，我们同时维护 $g_{\mathcal{S}}$ 表示 $\sum \limits _ {k \in \Omega} f_{\mathcal{S}, k}$ 就能快速转移了。

答案便是 $\sum \limits _ {\mathcal{S} \subseteq \Omega} g_{\mathcal{S}}$。

时间复杂度 $\Theta(n 2 ^ {|\Omega|})$，就差一点点了，似乎差一个 $\cfrac{1}{2}$ 的常数，上哪找去呢？

发现，枚举对于每一个包含 $s_i$ 的 $\mathcal{S}$ 是 $\Theta(n)$ 的，但是我们完全可以只枚举 $\mathcal{T} \subseteq \Omega \setminus \lbrace s_i \rbrace$，而 $\mathcal{S} = \mathcal{T} \cup \lbrace s_i \rbrace$，这样就有了一个 $\cfrac{1}{2}$ 的常数，能够通过。

当然，聪明的读者肯定会发现，空间也可以有一个 $\cfrac{1}{2}$ 的常数，因为只有对于 $k \in \mathcal{S}$ 的 $f_{\mathcal{S}, k}$ 才是有效的，程序二进制上体现为这一位一定为 $1$，我们可以扣掉 $\mathcal{S}$ 在 $k$ 位的 $1$，然后把之后的比特位向前挪动一格，这样就能节约空间。

## 代码

快到飞起的[提交记录](https://atcoder.jp/contests/abc215/submissions/57148690)。为了观感，以下是没有卡空间的代码。

```cpp
#include <cstdio>
using namespace std;

using mint = int;
using sint = long long;

constexpr const mint mod = 998244353;

constexpr inline mint add(const mint a, const mint b) {
    return a + b >= mod ? a + b - mod : a + b;
}

template <typename... Types>
inline mint& toadd(mint &a, Types... b) {
    return a = add(a, b...);
}

const int N = 1010, M = 10;

int n, val[N];
char str[N];

mint dp[1 << M][M], g[1 << M];

signed main() {
    scanf("%d%s", &n, str + 1);
    for (int i = 1; i <= n; ++i) val[i] = str[i] - 'A';
    dp[1 << val[1]][val[1]] = 1;
    g[1 << val[1]] = 1;
    for (int i = 2; i <= n; ++i) {
        int ST = ((1 << M) - 1) ^ 1 << val[i];
        for (int S = ST; ; S = (S - 1) & ST) {
            int st = S | 1 << val[i];
            toadd(g[st], dp[st][val[i]]);
            toadd(g[st], g[st ^ 1 << val[i]]);
            toadd(dp[st][val[i]], dp[st][val[i]]);
            toadd(dp[st][val[i]], g[st ^ 1 << val[i]]);
            if (!S) break;
        }
        toadd(dp[1 << val[i]][val[i]], 1);
        toadd(g[1 << val[i]], 1);
    }
    mint ans = 0;
    for (int st = 0; st < 1 << M; ++st)
        toadd(ans, g[st]);
    printf("%d", ans);
    return 0;
}
```

## 后记

一道大水题，但是完全可以优化，别的题解都太劣了。以及本来想申请撤下一篇题解的，但是发现他已经被禁用专栏了，乐。

希望我的题解能给大家带来启示和帮助。

---

### 题解 9：AT_abc215_e [ABC215E] Chain Contestant 题解

- 作者：_zzzzzzy_（UID 715244）
- 发布时间：2023-03-11 10:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z6c2n05c

## 思路
考虑状压 DP，我们设 $dp[i][ch][st]$ 表示在前 $i$ 个里面选 $ch$ 表示选的序列以 $ch$ 结尾，$st$ 表示选的字母的状态，范围是 $2^{10}$。

先转移不选第 $i$ 个点的，可以写出转移式 $dp[i][ch][st]=dp[i-1][ch][st]$。

然后转移选第 $i$ 个点的，枚举转移的状态 $st$，我们再分成两种情况，如果选过那一种字符，就只存在一种转移 $dp[i][ch][st]=dp[i][ch][st]+dp[i-1][ch][st]$，表示将第 $i$ 个字符接在后面，显然只能最后一个字符是 $ch$ 才能进行转移，然后考虑没有选过的情况，这种好想的多就不解释了，$dp[i][ch][st|(1<<ch)]=dp[i][ch][st|(1<<ch)]+dp[i-1][x][st]$，这里的 $x$ 表示的是暴力枚举的字符串的最后的那一个字符。

最后一步就是初始化，我们可以想到当我们不选时显然是有一种情况的 $dp[0][0][0]=1$，最后记得减去 $dp[0][0][0]$，因为不能有空串。

当然这个 DP 还可用滚动数组来优化掉一维，但因为没有超空间就没优化。

[代码](https://atcoder.jp/contests/abc215/submissions/39559766)

---

### 题解 10：[ABC215E] Chain Contestant 题解

- 作者：Cyx20110930（UID 667017）
- 发布时间：2023-06-17 09:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bq4ltxv4

**本题是状压好题。**

一看 $n=1000$ 不能暴力枚举选或不选，否则是一个 $O(2^n)$，这得 T 到飞起，那么就想到用状压。

状压，本质是 dp，只是将一个繁琐的状态转为一个简单的数或简洁的字符串，是一种优化。

本题状压是考虑让 A~J 的状态转为 01 字符串，代码就不放了。

三维 dp，数组是 dp[看的当前比赛][最后一场比赛][每种比赛是否打过]，$O(1000\times10\times2^{10})=O(10240000)$，但其实跑不满，所以不用担心复杂度。

**核心部分：如果相同就可以放后面，如果没打过也可以放后面或单独作为开头。**

代码就不放了，应该说的很明白了。

---

