# CF71E Nuclear Fusion

- 难度：提高+/省选−（difficulty=5）
- 标签：记忆化搜索, 状压 DP
- 提供者：洛谷
- 时间限制：1500 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF71E

## 题目描述

一道化学题。

你有 $n$ 个原子，每个原子都有它的“原子序数”（即排在元素周期表中的第几个）。

你可以将任意两个原子合成为一个新的原子（新原子原子序数为两个融合的原子的原子序数之和）。新的原子也可以继续合成。

这个问题的困难在于，它只能将两个原子合成一个新原子，而不允许将一个原子分裂成几个原子。

你的任务是：将已有的 $n$ 个原子合成为 $k$ 个希望得到的新原子。

## 输入格式

第一行：整数 $n$ 和 $k$($1\le k\le n\le 17$)。

第二行：$n$ 个已有的原子的符号（以空格分隔）。

原子的符号与化学元素周期表中的符号一致，可能有相同的多个原子。

第三行：$k$ 个希望得到的新原子的符号（以空格分隔）。

## 输出格式

如果不可能合成所需的原子，请在的情况下打印 `NO`。

否则，第一行输出 `YES`。

第 $2-k+1$ 行，以 `x1+x2+...+xt->yi` 格式输出，$x_i$ 是已有的原子，$y_i$ 是希望得到的原子。（详情可参考示例）

## 样例

### 样例输入 #1

```text
10 3
Mn Co Li Mg C P F Zn Sc K
Sn Pt Y
```

### 样例输出 #1

```text
YES
Mn+C+K-&gt;Sn
Co+Zn+Sc-&gt;Pt
Li+Mg+P+F-&gt;Y
```

### 样例输入 #2

```text
2 1
H H
He
```

### 样例输出 #2

```text
YES
H+H-&gt;He
```

### 样例输入 #3

```text
2 2
Bk Fm
Cf Es
```

### 样例输出 #3

```text
NO
```

## 提示

原子序数和元素周期表请自行百度。（原子序数不超过 $100$）

注意：原子的合成不是化学方程式，而只是原子序数相加。

第一个例子的反应如下：

![](https://espresso.codeforces.com/6f2ce1bed492cbe40ff1bb4600fe53aebc680ace.png)

![](https://espresso.codeforces.com/edbd66c81b30040884ff79761e8a0ff37dc1fa9d.png)

![](https://espresso.codeforces.com/9f68585680e3f916d2ec79a9aac68b2ee880cba7.png)

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 CF71E 【Nuclear Fusion】

- 作者：lx_zjk（UID 107377）
- 发布时间：2019-10-31 09:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4h1fjhjj

~~我好像是$luogu$第一个$A$掉的人 不过 我还是那么菜~~

首先$(1<=k <= n <= 17)$ 想到状态压缩 

首先是预处理吧

通过计算预处理出来$sum$数组 表示当前$state$下选择元素的原子序数之和

如果$sum[state] == b[i]$那么说明当前选的元素可以凑成新的元素 那么如果要转移 那么就枚举 他前面那一位 选过的数肯定不能选 所以我们要枚举$state$的子集

子集枚举
```cpp
for (int t = s; t; t = s & (t - 1)) do something
```

## $code$
```cpp
#include <cstdio>
#include <cstring>
#include <cmath>
#include <algorithm>
#include <iostream>
#include <set>
#include <map>
#include <queue>

using namespace std;

typedef long long ll;

const int INF = 2139062143;

#define DEBUG(x) std::cerr << #x << " = " << x << std::endl

inline ll read() {
    ll f = 1, x = 0;char ch;
    do {ch = getchar();if (ch == '-')f = -1;} while (ch > '9' || ch < '0');
    do {x = x * 10 + ch - '0';ch = getchar();} while (ch >= '0' && ch <= '9');
    return f * x;
} 

const int MAX_S = (1 << 18) + 5;
const int MAX_N = 20 + 5;

string element[110] = {"","H","He","Li","Be","B","C","N","O","F","Ne","Na","Mg","Al","Si","P","S","Cl","Ar","K","Ca","Sc","Ti","V","Cr","Mn","Fe","Co","Ni","Cu","Zn","Ga","Ge","As","Se","Br","Kr","Rb","Sr","Y","Zr","Nb","Mo","Tc","Ru","Rh","Pd","Ag","Cd","In","Sn","Sb","Te","I","Xe","Cs","Ba","La","Ce","Pr","Nd","Pm","Sm","Eu","Gd","Tb","Dy","Ho","Er","Tm","Yb","Lu","Hf","Ta","W","Re","Os","Ir","Pt","Au","Hg","Tl","Pb","Bi","Po","At","Rn","Fr","Ra","Ac","Th","Pa","U","Np","Pu","Am","Cm","Bk","Cf","Es","Fm"};
map < string, int > mp;
string s1[MAX_N], s2[MAX_N]; 
int n, k, a[MAX_N], b[MAX_N], sum[MAX_S], f[MAX_N][MAX_S], pre[MAX_N][MAX_S];

int main() {
	for (int i = 1; i <= 100; i ++ ) mp[element[i]] = i;
	n = read (); k = read ();
	for (int i = 0; i < n; i ++ ) {
		cin >> s1[i];
		a[i] = mp[s1[i]];
	}
	for (int i = 0; i < k; i ++ ) {
		cin >> s2[i];
		b[i] = mp[s2[i]];
	}
//	for (int i = 0; i < n; i ++ ) DEBUG (a[i]);
//	for (int i = 0; i < k; i ++ ) DEBUG (b[i]);
	for (int s = 0; s < (1 << n); s ++ )
		for (int i = 0; i < n; i ++ )
			if (s & (1 << i)) sum[s] += a[i];
//	for (int s = 0; s < (1 << n); s ++ ) DEBUG (sum[s]);
    reverse (s2, s2 + k);
    reverse (b, b + k);
	memset(f, 0, sizeof (f));
    f[0][0] = 1;
    int full = (1 << n) - 1;
	for (int i = 0; i < k; i ++ ) {
		for (int mask = 0; mask < (1 << n); mask ++ ) {
			if (sum[mask] != b[i]) continue;
			int s = full ^ mask;
			for (int t = s; t; t = s & (t - 1)) {
				if (f[i][t]) {
					f[i + 1][mask | t] = 1;
					pre[i + 1][mask | t] = t;
				}

			}		
			if (f[i][0]) {
				f[i + 1][mask] = 1;
				pre[i + 1][mask] = 0;
			}
		}
	}
	if (!f[k][(1 << n) - 1]) {
		puts ("NO");
		return 0;
	}
	puts ("YES");
	int left = (1 << n) - 1;
    for (int i = k; i > 0; --i) {
        int mask = (left ^ pre[i][left]);
        int out = 0;
        for (int j = 0; j < n; ++j) {
            if (mask & 1 << j) {
                if (out ++ > 0) cout << "+";
                cout << s1[j];
            }
        }
        cout << "->" << s2[i - 1] << endl;
        left = pre[i][left];
    }
	return 0;
}
```

---

### 题解 2：CF71E Nuclear Fusion   题解

- 作者：lifestyle_AC（UID 996819）
- 发布时间：2026-06-24 08:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/10aa3u32

思路：首先看出是状压 dp，那就不妨先尝试设一个状态：

- $dp_{i,j}$ 表示为处理到第 $i$ 个元素，此时选的状态为 $j$ 时是否可能，可能的话就记录状态，这个我们稍后再说。

那么如果我们枚举了当前和为第 $i$ 个原子序数的子集该怎么转移呢？

这里我们设截至到上一层的总状态为 $a$，这一层的选择的状态为 $b$。其中，根据题目要求，我们知道这其中 $ a \cap b$ 一定为 0。那么如果当前 $j$ 的状态是 $ a \cup b $ 所组成的集合，可以得出 $dp_{i,j}$ 的可能性是由 $dp_{i-1,a}$ 转移过来的，那么我们就只需看 $dp_{i-1,a}$ 是否可行了。

根据上面的推断我们可以看出，如果 for 循环枚举两层状态的话，要先枚举上一层，因为如果上一层的状态不满足，那么就无需枚举这一层的状态，直接 continue 即可，可省时间复杂度。

#### 重点：怎么存状态？

如果当 $dp_{i-1,a}$ 的状态满足的话，我们就要存下来。可以建立一个数组存取为当前总状态时选择这一层的状态（也就是把上文的 $b$ 存下来），以及一个数组存从上一层哪个状态转移过来的（也就是把 $a$ 存下来）。

如果看不懂的话，这里有一段代码示例：

```cpp
dp[i][x|j]=1;
cun[i][x|j]=j;
qian[i][x|j]=x;
```

注：代码里面的 $x$ 表示的就是 $a$，代码里面的 $j$ 就是 $b$， $ x \mid j$ 表示的就是文章里的当前总状态 $j$。可以看到，我使用 cun 数组存下了当前总状态时的当前状态。使用 qian 数组存下了当前总状态是的前驱总状态。

将所有状态都存好了以后，就可以从后往前找了，我们从第 $k$ 层枚举每一个状态，找到一个可行的状态来往前跳，直到跳到第 1 层，而如果第 $k$ 层都没有可行状态，那么一定是不可以的。

样例代码：

```
bool flag=0;
int	dang;
for(int i=0;i<(1<<n);i++){
	if(dp[k][i]){
		flag=1;
		dang=i;
		break;
	}
}
if(!flag){
	printf("NO");
	return 0;
}
printf("YES\n");
int now=k;
while(now){
	int zhuang=cun[now][dang];
	for(int j=0;j<n;j++){
		if(zhuang&(1<<j)){
			ans[now].push_back(j+1);
		}
	}
	dang=qian[now][dang];
	now--;
}
```

注：因为是从前往后找，就需要一个 vector 把每一次所需要的元素下标存下来。

#### 在所有代码完成前还有最后三点：

- 和为当前层的原子序数的集合要提前枚举，节省时间复杂度。
- 提前用 map 把每个元素的原子序数存好。
- 可以看出 dp 初始状态是 $dp_{0,0} = 1$。

#### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
string a[20],c[20];
int b[20],d[20];
int dp[20][200005],cun[20][200005],qian[20][200005];
vector<int> ans[20],he[20];
map<string, int> mp = {
    {"H", 1},   {"He", 2},  {"Li", 3},  {"Be", 4},  {"B", 5},
    {"C", 6},   {"N", 7},   {"O", 8},   {"F", 9},   {"Ne", 10},
    {"Na", 11}, {"Mg", 12}, {"Al", 13}, {"Si", 14}, {"P", 15},
    {"S", 16},  {"Cl", 17}, {"Ar", 18}, {"K", 19},  {"Ca", 20},
    {"Sc", 21}, {"Ti", 22}, {"V", 23},  {"Cr", 24}, {"Mn", 25},
    {"Fe", 26}, {"Co", 27}, {"Ni", 28}, {"Cu", 29}, {"Zn", 30},
    {"Ga", 31}, {"Ge", 32}, {"As", 33}, {"Se", 34}, {"Br", 35},
    {"Kr", 36}, {"Rb", 37}, {"Sr", 38}, {"Y", 39},  {"Zr", 40},
    {"Nb", 41}, {"Mo", 42}, {"Tc", 43}, {"Ru", 44}, {"Rh", 45},
    {"Pd", 46}, {"Ag", 47}, {"Cd", 48}, {"In", 49}, {"Sn", 50},
    {"Sb", 51}, {"Te", 52}, {"I", 53},  {"Xe", 54}, {"Cs", 55},
    {"Ba", 56}, {"La", 57}, {"Ce", 58}, {"Pr", 59}, {"Nd", 60},
    {"Pm", 61}, {"Sm", 62}, {"Eu", 63}, {"Gd", 64}, {"Tb", 65},
    {"Dy", 66}, {"Ho", 67}, {"Er", 68}, {"Tm", 69}, {"Yb", 70},
    {"Lu", 71}, {"Hf", 72}, {"Ta", 73}, {"W", 74}, {"Re", 75},
    {"Os", 76}, {"Ir", 77}, {"Pt", 78}, {"Au", 79}, {"Hg", 80},
    {"Tl", 81}, {"Pb", 82}, {"Bi", 83}, {"Po", 84}, {"At", 85},
    {"Rn", 86}, {"Fr", 87}, {"Ra", 88}, {"Ac", 89}, {"Th", 90},
    {"Pa", 91}, {"U", 92},  {"Np", 93}, {"Pu", 94}, {"Am", 95},
    {"Cm", 96}, {"Bk", 97}, {"Cf", 98}, {"Es", 99}, {"Fm", 100}
};
int main(){
    int n,k;
    scanf("%d %d",&n,&k);
    for(int i=1;i<=n;i++){
    	cin>>a[i];
    	b[i]=mp[a[i]];//转成数字形式方便计算 
	}
	for(int i=1;i<=k;i++){
		cin>>c[i];
		d[i]=mp[c[i]];//同上 
	}
	for(int l=1;l<=k;l++){//预处理 
		for(int i=0;i<(1<<n);i++){
			int lin=0;
			for(int j=0;j<n;j++){
				if(i&(1<<j)){
					lin+=b[j+1];
				}
			}
			if(lin==d[l]){
				he[l].push_back(i);
			}
		}
	}
	dp[0][0]=1;//初始状态 
	for(int i=1;i<=k;i++){
		for(int x=0;x<(1<<n);x++){//枚举上一层 
			if(!dp[i-1][x]){
				continue;
			}
			for(auto j:he[i]){//枚举当前层的合法状态 
				if(x&j){//如有重叠 
					continue;
				}
				dp[i][x|j]=1;
				cun[i][x|j]=j;
				qian[i][x|j]=x;
			}
		}
	}
	bool flag=0;//在最后一层寻找 
	int	dang;
	for(int i=0;i<(1<<n);i++){
		if(dp[k][i]){
			flag=1;
			dang=i;
			break;
		}
	}
	if(!flag){
		printf("NO");
		return 0;
	}
	printf("YES\n");
	int now=k;//从后往前找 
	while(now){
		int zhuang=cun[now][dang];
		for(int j=0;j<n;j++){
			if(zhuang&(1<<j)){
				ans[now].push_back(j+1);
			}
		}
		dang=qian[now][dang];//跳到上一层 
		now--;
	}
	for(int i=1;i<=k;i++){//按格式输出 
		bool flag=0;
		for(auto y:ans[i]){
			if(!flag){
				flag=1;
				cout<<a[y];
			}
			else{
				cout<<"+"<<a[y];
			}
		}
		printf("->");
		cout<<c[i];
		printf("\n");
	}
    return 0;
}
```

完结撒花。

---

### 题解 3：题解 CF71E 【Nuclear Fusion】

- 作者：zpyyy（UID 91812）
- 发布时间：2020-01-14 13:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xwx3shpb

本题题意为:
求一组数能不能其中几个相加得出另一组数。


发现数据很小，于是想到状压。

然后dfs枚举状态。
一开始用打表的方法把原子符号变为数字。dfs(tot,sum,q)表示目前完成了tot个原子，目前原子序数累加的和，用q来表示a数组各元素取或不取。枚举原子a[i]。如果没有取过，就dfs取这个原子。

加个记忆化，比dp跑得快多了
code:
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=25;
string names[] = {" ","H","He","Li","Be","B","C","N","O","F","Ne","Na","Mg","Al","Si","P","S","Cl","Ar","K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu","Zn" ,"Ga", "Ge", "As" ,"Se" ,"Br" ,"Kr" ,"Rb" ,"Sr" ,"Y" ,"Zr" ,"Nb", "Mo" ,"Tc" ,"Ru" ,"Rh" ,"Pd" ,"Ag" ,"Cd" ,"In" ,"Sn" ,"Sb" ,"Te" ,"I" ,"Xe" ,"Cs", "Ba" ,"La", "Ce" ,"Pr" ,"Nd" ,"Pm" ,"Sm", "Eu" ,"Gd", "Tb" ,"Dy" ,"Ho" ,"Er" ,"Tm" ,"Yb" ,"Lu", "Hf" ,"Ta", "W", "Re", "Os" ,"Ir" ,"Pt" ,"Au", "Hg", "Tl", "Pb", "Bi" ,"Po" ,"At", "Rn" ,"Fr", "Ra" ,"Ac" ,"Th" ,"Pa", "U" ,"Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es" ,"Fm"};
int n,k,flag;
int a[N],b[N];
bool f[105][140000];
vector<int> ans; 
int getid(string x) {
	for(int i=1;i<=100;i++)
	if(names[i]== x) return i;
}
string getst(int i) {
	return names[i];
}
void mprint(){
	int sum=0,j=0;
	for(int i=0;i<ans.size();i++){
		sum+=ans[i];
		cout<<getst(ans[i]);
		if(sum==b[j]){
			printf("->");
			cout<<getst(b[j++]);
			printf("\n");
			sum=0;
		}
		else printf("+");
	}
}
void dfs(int tot,int sum,int q){
	if(sum==b[tot]){
		if(tot==k) {
			flag=1;
			printf("YES\n");	
			mprint();
		}
		else dfs(tot+1,0,q);//下一个
	}
	if(sum>b[tot]) return;//减枝
	if(f[tot][q]) return;//记忆化
	for(int i=0;i<n&&(!flag);i++){
		if(q&(1<<i)) continue;
		else {
			ans.push_back(a[i]);
			dfs(tot,sum+a[i],q|(1<<i));
			ans.pop_back();//回溯
		}
	}
	f[tot][q]=1；
}
int main(){
	scanf("%d%d",&n,&k);
	for(int i=0;i<n;i++){
		string s;cin>>s;
		a[i]=getid(s);
	}
	for(int i=0;i<k;i++){
		string s;cin>>s;
		b[i]=getid(s);
	}
	dfs(0,0,0);
	if(!flag) printf("NO");
	return 0;
}
```

---

### 题解 4：Nuclear Fusion 题解

- 作者：ZBH_799（UID 951739）
- 发布时间：2024-03-09 10:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5rfe5v8x

## 题目分析
首先，因为字符串不方便进行运算，所以我们要利用元素周期表将其换成它的原子序数。下图是元素周期表：

![](https://cdn.luogu.com.cn/upload/image_hosting/oxrcycsb.png)

接下来就可以开始做题了，以下设 $a_i$ 表示已有的原子的序数，$b_i$ 表示最终的原子的序数。看到数据范围 $1 \le N \le 17$，立刻就可以想到状压 DP。设 $sum_{\mathbb{S}}$ 表示用 $\mathbb{S}$ 中的原子能融合成的原子的序数，那么 $sum_{\mathbb{S}}=\sum{a_i}(i \in \mathbb{S})$。设 $dp_{i,\mathbb{S}}$ 表示用 $\mathbb{S}$ 中的元素能否凑出第 $i$ 个原子，用全集 $\mathbb{U}$ 中剩下的元素能否凑出前 $i-1$ 个原子。首先，如果 $sum_{\mathbb{S}} \ne b_i$，那么 $dp_{i,\mathbb{S}}$ 就等于 $0$。接着，我们就要把剩下的元素构成的集合 $\mathbb{D}$ 算出来，而 $\mathbb{D}$ 自然就等于 $\mathbb{U}-\mathbb{S}$。然后，因为用 $\mathbb{D}$ 中的元素不一定能凑出前 $i-1$ 个原子，但用 $\mathbb{D}$ 的子集中的元素却有可能凑出前 $i-1$ 个原子，所以我们要枚举 $\mathbb{D}$ 的子集 $\mathbb{T}$，如果 $dp_{i-1,\mathbb{T}}=1$，那么 $dp_{i,\mathbb{S}}$ 就等于 $1$（注意，$\mathbb{T}$ 也可以为空集）。注意到，这个题目还要求输出方案，所以我们要在转移时记录路径，最后沿着记录的路径输出就行了。
## AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=1<<17;
map<string,int>id;
string elements[105]={"", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al","Si","P", "S", "Cl", "Ar", "K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co","Ni", "Cu","Zn", "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr", "Nb", "Mo","Tc","Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn", "Sb", "Te", "I", "Xe", "Cs", "Ba","La","Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm","Yb", "Lu","Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg", "Tl", "Pb", "Bi", "Po","At","Rn", "Fr", "Ra", "Ac", "Th", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf","Es", "Fm"};
int n,m,a[20],b[20],sum[maxn],pre[20][maxn];
bool dp[20][maxn];
string s1[20],s2[20];
int main(){
	for(int i=1;i<=100;i++){
		id[elements[i]]=i;
	}
	scanf("%d %d",&n,&m);
	for(int i=1;i<=n;i++){
		cin>>s1[i];
		a[i]=id[s1[i]];
	}
	for(int i=1;i<=m;i++){
		cin>>s2[i];
		b[i]=id[s2[i]];
	}
	reverse(b+1,b+m+1);
	reverse(s2+1,s2+m+1);
	int N=(1<<n)-1;
	for(int i=0;i<=N;i++){
		for(int j=1;j<=n;j++){
			if(i&(1<<(j-1))){
				sum[i]+=a[j];
			}
		}
	}
	dp[0][0]=true;
	for(int i=0;i<m;i++){
		for(int j=0;j<=N;j++){
			if(sum[j]!=b[i+1]){
				continue;
			}
			int s=N^j;
			for(int k=s;k;k=s&(k-1)){
				if(dp[i][k]){
					dp[i+1][j|k]=true,pre[i+1][j|k]=k;
				}
			}
			if(dp[i][0]){
				dp[i+1][j]=true,pre[i+1][j]=0;
			}
		}
	}
	if(!dp[m][N]){
		puts("NO");
		return 0;
	}
	puts("YES");
	int tmp=N;
	for(int i=m;i>=1;i--){
		int s=tmp^pre[i][tmp],cnt=0;
		for(int j=1;j<=n;j++){
			if(s&(1<<(j-1))){
				if(cnt){
					cout<<'+';
				}
				cout<<s1[j];
				cnt++;
			}
		}
		cout<<"->"<<s2[i]<<endl;
		tmp=pre[i][tmp];
	}
	return 0;
}
```

---

### 题解 5：题解 CF71E 【Nuclear Fusion】

- 作者：Mihari（UID 125355）
- 发布时间：2020-08-05 20:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f0b2yh3c

# 题目

[传送门](https://www.luogu.com.cn/problem/CF71E)

# 题解

~~这个原子序数是真的狗~~

首先，看一下那可怜的数据范围：$1\le k\le n\le 17$，那么小？考虑直接暴力...

考虑定义暴力函数 `dfs(const int now,const int s)` 为我们已经处理到目标原子 $now$，而剩下的元素情况为 $s$ 的局面，显然 $s$ 是一个小雨等于 $2^{17}$ 的二进制串，显然，我们选择的组成 $now$ 的原子一定是 $s$ 的子集，可以这样枚举子集：

```cpp
for(int t=s;t;t=(t-1)&s)
```

在这些子集中，找一个子集使得他们的和刚好为 $b[now]$ 的值，最后如果 $now=k+1$ 并且 $s=0$ 时，找到合法解并直接输出。

为了降低复杂度，我们可以定义一个记忆化数组 `bool failed[]` 表示 `dfs(now,s)` 是否失败过，如果曾经失败过就不用再找了

状态有 $17\times 2^{17}$，子集的枚举是 $2^{17}$，极限复杂度似乎为 $\mathcal O(17\times 2^{17}\times 2^{17})$，但是由于我们每一次枚举子集，都只会把 $1$ 变成 $0$，而 $0$ 再也变不回 $1$，所以之多只有 $17$ 层，时间复杂度为 $\mathcal O(17\times 17\times 2^{17})=\mathcal O(37879808)$

# 代码

```cpp
https://www.cnblogs.com/Arextre/p/13442435.html
```

---

